import torch


def get_device_info():

    if torch.cuda.is_available():

        return {
            "device": torch.cuda.get_device_name(0),
            "memory_gb": round(
                torch.cuda.get_device_properties(0).total_memory
                / (1024 ** 3),
                2
            )
        }

    return {
        "device": "CPU",
        "memory_gb": "N/A"
    }