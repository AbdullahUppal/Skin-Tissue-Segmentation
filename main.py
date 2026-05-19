from vset import Vset
from calc import calculations
import torch

from constant import TEST_FILES
        

if __name__ == "__main__":
    # Using GPU for processing if avaiable
    print(torch.cuda.is_available())
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Using device: {device}")
    devNumber = torch.cuda.current_device()
    print(f"Currect device number: {devNumber}")
    devName=torch.cuda.get_device_name(devNumber)
    print(f"GPU name is: {devName}")

    data = Vset()
    calc = calculations()

    dice = data.get_vset_safe_segmented_data(TEST_FILES, "./results/")

    print(f"Dice Coefficient: {dice}")


    




    