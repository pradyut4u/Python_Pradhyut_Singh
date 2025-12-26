import logging
import os
from datetime import datetime

class Logger:
    def __init__(self, dir_name: str = "Steinlab"):
        self.log_dir = os.path.join(dir_name, "logs")
        os.makedirs(self.log_dir, exist_ok=True)

        self.log_file = os.path.join(self.log_dir,  "agent_execution.log")

        for handler in logging.root.handlers[:]:
            logging.root.removeHandler(handler)

        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s | %(levelname)s | %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S',
            handlers=[
                logging.FileHandler(self.log_file),
                logging.StreamHandler()
            ]
        )

        self.logger = logging.getLogger("AgentLogger")

    def log_step(self, agent_name: str, input_data: any, output_data: any, status: str):
        message = (
            f"Agent: {agent_name} | "
            f"Input: {input_data} | "
            f"Output: {output_data} | "
            f"Status: {status}"
        )

        if status == "success":
            self.logger.info(message)
        else:
            self.logger.error(message)

logger = Logger()