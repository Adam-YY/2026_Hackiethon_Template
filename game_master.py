"""
AI Game Master flow.

This module is the "game logic" layer: it keeps track of the current story,
player stats, and the decision count, and asks the AI for the next turn.
"""

from AI_model import call_ai_game_master, MAX_DECISIONS

# Starting stats for a new player.
DEFAULT_STATS = {"HP": 100, "Mana": 50, "Gold": 10, "Bullets": 10}


def _apply_stat_update(stats, update):
    """Apply absolute stat values from the AI (if provided)."""
    # The AI may return a partial stats dict; we only update known keys.
    if not update:
        return dict(stats)
    out = dict(stats)
    for key, value in update.items():
        if key in out:
            # Clamp at 0 so stats never go negative.
            out[key] = max(0, int(value))
    return out


def initial_state():
    """
    Returns the first game state.
    Keys: story_text, options, stats, game_over, ending_title, ending_description,
          decision_count, history
    """
    stats = dict(DEFAULT_STATS)
    history = []

    # First AI turn: introduce the story and present the first 3 choices.
    ai_result = call_ai_game_master(
        decision_history=history,
        current_stats=stats,
        decision_number=1,
        last_player_action=None,
        is_first_ai_turn=True,
    )

    # Update stats if the AI provided any changes.
    stats = _apply_stat_update(stats, ai_result.get("stats"))

    return {
        "story_text": ai_result.get("story_text", ""),
        "options": ai_result.get("options", []),
        "stats": stats,
        "game_over": ai_result.get("game_over", False),
        "ending_title": ai_result.get("ending_title", ""),
        "ending_description": ai_result.get("ending_description", ""),
        "decision_count": 0,
        "history": history,
    }


def advance(state, option_index):
    """
    Advance the game by one player choice. Returns a new state dict.
    If the choice is invalid or the game is over, returns state unchanged.
    """
    if state.get("game_over"):
        return state

    options = state.get("options") or []
    if option_index < 0 or option_index >= len(options):
        return state

    # Resolve the choice the player clicked.
    choice_text = options[option_index]
    stats = dict(state.get("stats") or DEFAULT_STATS)
    history = list(state.get("history") or [])

    # Record the player's choice so the AI can reference it later.
    history.append({"script_id": "AI", "choice": choice_text})

    decision_count = state.get("decision_count", 0) + 1
    if decision_count >= MAX_DECISIONS:
        # Hard cap: force an ending if the player has made too many choices.
        return {
            "story_text": state.get("story_text", ""),
            "options": [],
            "stats": stats,
            "game_over": True,
            "ending_title": "The Hour Has Come",
            "ending_description": "Your journey ends here. The city of Orizon continues to turn, steam and smoke rising into the sky.",
            "decision_count": decision_count,
            "history": history,
        }

    # Next AI turn: continue the story based on the last choice.
    ai_result = call_ai_game_master(
        decision_history=history,
        current_stats=stats,
        decision_number=decision_count + 1,
        last_player_action=choice_text,
        is_first_ai_turn=False,
    )

    # Apply any stat changes returned by the AI.
    stats = _apply_stat_update(stats, ai_result.get("stats"))

    return {
        "story_text": ai_result.get("story_text", ""),
        "options": ai_result.get("options", []) if not ai_result.get("game_over") else [],
        "stats": stats,
        "game_over": ai_result.get("game_over", False),
        "ending_title": ai_result.get("ending_title", ""),
        "ending_description": ai_result.get("ending_description", ""),
        "decision_count": decision_count,
        "history": history,
    }
