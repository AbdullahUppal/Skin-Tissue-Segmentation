import cv2 as cv
import os
import numpy as np

from constant import TRAIN_FILES, TRAIN_MASKS, TEST_MASKS
from calc import calculations

class Vset:
    
    def __init__(self):
        self.background_maskcolor = [0, 0, 0]
        self.keratin_maskcolor = [224,224,224]
        self.epidermis_maskcolor = [112,48,160]
        self.dermis_maskcolor = [190,225,0]
        self.dermal_epidermal_maskcolor = [225,172,225]

    def get_vset(self):
        pics = os.listdir(TRAIN_FILES)
        covers = os.listdir(TRAIN_MASKS)
        background_vset, keratin_vset, Epidermis_vset, dermis_vset, dermal_epidermal_vset = np.zeros(256, dtype="int")

        for z in range(0, len(pics)):
            img = cv.imread(TRAIN_FILES+pics[z], 0)
            mask = cv.imread(TRAIN_MASKS+covers[z])
            for x in range(0, mask.shape[0]):
                for y in range(0, mask.shape[1]):
                    for z in self.background_maskcolor:
                        # print(mask[x][y])
                        if all(mask[x][y] == z):
                            background_vset[img[x][y]]+=1
                            break
                    for z in self.keratin_maskcolor:
                        # print(mask[x][y])
                        if all(mask[x][y] == z):
                            keratin_vset[img[x][y]]+=1
                            break
                    for z in self.epidermis_maskcolor:
                        # print(mask[x][y])
                        if all(mask[x][y] == z):
                            Epidermis_vset[img[x][y]]+=1
                            break
                    for z in self.dermis_maskcolor:
                        # print(mask[x][y])
                        if all(mask[x][y] == z):
                            dermis_vset[img[x][y]]+=1
                            break
                    for z in self.dermal_epidermal_maskcolor:
                        # print(mask[x][y])
                        if all(mask[x][y] == z):
                            dermal_epidermal_vset[img[x][y]]+=1
                            break
        return self.normalize_vset(background_vset), self.normalize_vset(keratin_vset), self.normalize_vset(Epidermis_vset), self.normalize_vset(dermis_vset), self.normalize_vset(dermal_epidermal_vset)
        
    def get_vset_safe_segmented_data(self, test_files_path, result_path):
        background_vset, keratin_vset, Epidermis_vset, dermis_vset, dermal_epidermal_vset = self.getall_vset()
        background_vset, keratin_vset, Epidermis_vset, dermis_vset, dermal_epidermal_vset = self.normalize_vset(background_vset), self.normalize_vset(keratin_vset), self.normalize_vset(Epidermis_vset), self.normalize_vset(dermis_vset), self.normalize_vset(dermal_epidermal_vset)
        pics = os.listdir(test_files_path)
        dice_sum = 0
        dice = {}
        for z in range(0, len(test_files_path)):
            cv.imwrite(result_path + pics[z], calculations.ccaf(test_files_path + pics[z], background_vset, [0, 0, 0]))
            cv.imwrite(result_path + pics[z], calculations.ccaf(test_files_path + pics[z], Epidermis_vset, [160, 48, 112]))
            cv.imwrite(result_path + pics[z], calculations.ccaf(test_files_path + pics[z], dermis_vset, [0, 255, 190]))
            cv.imwrite(result_path + pics[z], calculations.ccaf(test_files_path + pics[z], keratin_vset, [224, 224, 224]))
            cv.imwrite(result_path + pics[z], calculations.ccaf(test_files_path + pics[z], dermal_epidermal_vset, [224, 224, 224]))
        
             
            dice_co = calculations.dice_coefficient(result_path + pics[z], TEST_MASKS + pics[z])
            dice[str(pics[z])] = dice_co
            dice_sum += dice_co

        avg_dice_co = dice_sum / len(dice)

        return avg_dice_co

    
    def normalize_vset(self, vset):
        index_vset = []

        largest_value = -1
        largest_value_index = -1
        for y in range(0, 20):
            for x in range(0,len(vset)):
                if x in index_vset:
                    continue
                if vset[x] > largest_value:
                    largest_value = vset[x]
                    largest_value_index = x
            
            index_vset.append(largest_value_index)


