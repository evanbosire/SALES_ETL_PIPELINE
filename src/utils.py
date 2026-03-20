import logging
import os

def setup_logger():
    # Get the root folder of your project
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    # Ensure logs folder exists in root
    log_dir = os.path.join(project_root, "logs")
    os.makedirs(log_dir, exist_ok=True)

    # Full path to log file
    log_file = os.path.join(log_dir, "pipeline.log")

    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )