from stage_format import format_seconds


def _find_fever_block(data):
    """
    Look for a dict that has "enabled": true together with the fever
    fields (maxPoints / duration / killMultiplier). Checks the likely
    "fever" key first, then falls back to a recursive search so it still
    works if the block is nested somewhere else in the stage JSON.
    """

    def is_fever(d):
        return (
            isinstance(d, dict)
            and d.get("enabled") is True
            and "maxPoints" in d
        )

    if isinstance(data, dict):

        if is_fever(data.get("fever")):
            return data["fever"]

        if is_fever(data):
            return data

        for value in data.values():
            found = _find_fever_block(value)
            if found is not None:
                return found

    elif isinstance(data, list):

        for value in data:
            found = _find_fever_block(value)
            if found is not None:
                return found

    return None


class StageFever:

    def __init__(self, stage_data):

        block = _find_fever_block(stage_data)

        self.is_enabled = block is not None

        self.max_points = block.get("maxPoints", 0) if block else 0
        self.duration = block.get("duration", 0) if block else 0
        self.kill_multiplier = (
            block.get("killMultiplier", 100) if block else 100
        )

    def get_display_rows(self):

        return [
            ("Max Points", str(self.max_points)),
            ("Duration", format_seconds(self.duration)),
            ("Kill Multiplier", f"{self.kill_multiplier}%"),
        ]
