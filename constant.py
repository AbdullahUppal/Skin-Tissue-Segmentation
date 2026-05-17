import os
from dotenv import load_dotenv

load_dotenv()

TRAIN_FILES=os.getenv("TRAIN_FILES_PATH")
TRAIN_MASKS=os.getenv("TRAIN_MASKS_PATH")
TEST_FILES=os.getenv("TEST_FILES_PATH")
TEST_MASKS=os.getenv("TEST_MASKS_PATH")
