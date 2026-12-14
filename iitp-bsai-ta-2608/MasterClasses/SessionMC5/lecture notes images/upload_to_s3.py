"""Upload SessionMC5 lecture note images to S3."""
import os
from pathlib import Path

import boto3
from dotenv import load_dotenv

ENV = Path(
    "/Users/inno/Masai/Projects/iit_courses_content_githubrepo/Other Curriculum Projects - Github repo/curriculum-projects/00Resources Commands and Prompts/Command Center/.env"
)
load_dotenv(ENV)

BUCKET = os.environ["AWS_BUCKET_NAME"]
PREFIX = "iitp-bsai-ta-2608/masterclasses/sessionmc5"
BASE_URL = os.environ["AWS_BUCKET_URL"].rstrip("/")

s3 = boto3.client(
    "s3",
    region_name=os.environ["AWS_REGION"],
    aws_access_key_id=os.environ["AWS_ACCESS_KEY_ID"],
    aws_secret_access_key=os.environ["AWS_SECRET_ACCESS_KEY"],
)

images_dir = Path(__file__).parent
urls = {}
for path in sorted(images_dir.glob("sessionmc5-*.png")):
    key = f"{PREFIX}/{path.name}"
    s3.upload_file(str(path), BUCKET, key, ExtraArgs={"ContentType": "image/png"})
    url = f"{BASE_URL}/{key}"
    urls[path.name] = url
    print(f"Uploaded {path.name} -> {url}")

print("\n--- URL map ---")
for name, url in urls.items():
    print(f"{name}: {url}")
