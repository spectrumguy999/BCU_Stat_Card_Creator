
def frames_to_seconds(frames):

        return round(frames / 30, 1)


def format_seconds(frames):

        seconds = frames_to_seconds(frames)

        if seconds.is_integer():
            return f"{int(seconds)} s"

        return f"{seconds:.1f} s"