import cv2 as cv
import numpy as np
import os

from constant import TEST_FILES, TEST_MASKS

class calculations:

    @staticmethod
    def ccaf(imgstr, Vset, value):
        img1 = cv.imread(imgstr, 0)
        label = np.zeros((img1.shape[0], img1.shape[1], 3), dtype='int')
        # label = cv.imread(imgstr)
        for x in range(0, img1.shape[0]-1):
            for y in range(0, img1.shape[1]-1):
                if img1[x][y] in Vset:
                    if img1[x-1][y] in Vset or img1[x][y-1] in Vset:
                        label[x][y] = value
                    else:
                        label[x][y] = value
        return np.uint8(label)
    
    @staticmethod
    def dice_coefficient(calculated_mask, orig_mask_path):
        result_mask = cv.imread(calculated_mask)
        orig_mask = cv.imread(orig_mask_path)
        intersection = 0
        height, width, channels = result_mask.shape
        union = (width * height) * 2
        for x in range(0,height):
            for y in range(0,width):
                if result_mask[x][y] == orig_mask[x][y]:
                    intersection += 1
        
        dice_result = ( 2 * intersection ) / union
        return dice_result

