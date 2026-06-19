import ffmpeg

def process_video(input_path):
    output_path = "output_short.mp4"

    (
        ffmpeg
        .input(input_path)
        .filter("scale", 1080, 1920)
        .output(output_path)
        .run(overwrite_output=True)
    )

    return output_path