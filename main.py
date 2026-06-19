from agents.content_agent import generate_content
from agents.media_agent import process_video
from agents.youtube_agent import upload_short

def run_agent(video_path, notes):

    print("1. Generating content...")
    content = generate_content(notes)
    print(content)

    print("2. Processing video...")
    processed_video = process_video(video_path)

    print("3. Uploading to YouTube...")

    description = content["description"] + "\n\n" + " ".join(content["hashtags"])

    result = upload_short(
        processed_video,
        content["title"],
        description
    )

    print("DONE:", result)


if __name__ == "__main__":
    run_agent(
        "input.mp4",
        "A video showing me frying delicious donuts."
    )
    