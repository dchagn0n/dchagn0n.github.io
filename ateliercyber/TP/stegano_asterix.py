from PIL import Image
import cv2
import numpy as np
from IPython.display import display

# converting types to binary
def msg_to_bin(msg):
    if isinstance(msg, str):
        return ''.join(format(ord(i), "08b") for i in msg)
    elif isinstance(msg, bytes) or isinstance(msg, np.ndarray):
        return [format(i, "08b") for i in msg]
    elif isinstance(msg, int) or isinstance(msg, np.uint8):
        return format(msg, "08b")
    else:
        raise TypeError("Input type not supported")


# defining function to hide the secret message into the image
def hide_data(img, secret_msg):
    nBytes = img.shape[0] * img.shape[1] * 3 // 8
    print("Maximum Bytes for encoding:", nBytes)
    if len(secret_msg) > nBytes:
        raise ValueError("Error encountered insufficient bytes, need bigger image or less data!!")
    secret_msg += '#####'
    dataIndex = 0
    bin_secret_msg = msg_to_bin(secret_msg)

    dataLen = len(bin_secret_msg)

    # on parcours l'image
    # i: en ligne
    # j: en colonne
    for i in range(img.shape[0]):
        for j in range(img.shape[1]):
            # on parcours les pixel: RGB
            for k in range(3):
                if dataIndex < dataLen:
                    # TODO: mettre le bit du message secret à la place 
                    # du bit de poids faible pour chacun des 3 pixel
                    # img[i][j][k] = 
                    ###############
                    dataIndex += 1
                if dataIndex >= dataLen: 
                # no more text to hide, so we exit the program
                    break
            if dataIndex >= dataLen:
                break
        if dataIndex >= dataLen:
            break

    return img


def show_data(img):
    bin_data = ""
    for i in range(img.shape[0]):
        for j in range(img.shape[1]):
            for k in range(3):
                # TODO: récupérer le bit de poids faible 
                # afin de récupérer le message caché
                bin_data += '0'
    
    # Commantez la ligne suivante quand vous avez trouver la réponse
    bin_data = '010000110110010101100011011010010010000001101110001001110110010101110011011101000010000001110000011000010111001100100000011011000110010100100000011011010110010101110011011100110110000101100111011001010010000001100011011000010110001101101000111010010010111000100000010101100110111101110101011100110010000001100100011001010111011001100101011110100010000001110100011100100110111101110101011101100110010101110010001000000110110001100101001000000110110101100101011100110111001101100001011001110110010100100000011001000110000101101110011100110010000001101100001001110110100101101101011000010110011101100101001000000110011101110010011000010110001101100101001000001110000000100000011011000110000100100000011001100110111101101110011000110111010001101001011011110110111000100000011100110110100001101111011101110101111101100100011000010111010001100001001011100010001100100011001000110010001100100011'
    ####################
    allBytes = [bin_data[i: i + 8] for i in range(0, len(bin_data), 8)]
    decodedData = ""
    for bytes in allBytes:
        decodedData += chr(int(bytes, 2))
        if decodedData[-5:] == "#####":
            break
    return decodedData[:-5]
    
    
def encodeText():
    img_name = img_origin
    img = cv2.imread(img_name)
    
    print("The shape of the image is: ", img.shape)
    
    data = input("Enter data to be encoded: ")
    if len(data) == 0:
        raise ValueError('Data is Empty')

    file_name = img_encode 
    print("The new encoded image is named: ", file_name)
    
    encodedImage = hide_data(img, data) 
    cv2.imwrite(file_name, encodedImage)


def decodeText():
    img_name = img_decode
    print("The Steganographic image that has to be decoded is ", img_name)
    img = cv2.imread(img_name)

    ## TODO: afficher le message cacher dans l'image
    text = "TODO: Vous devez faire appel à la fonction qui va afficher le message caché dans l'image"
    #text = 
    #####################
    return text

def steganography():
    n = int(input("Image Steganography \n1. Encode the data \n2. Decode the data \n Select the option: "))
    if n == 1:
        print("\nEncoding...")
        ## TODO:
        print("TODO: Vous devez remplacer cette ligne de code par l'appel à la fonction qui va encoder le message secret dans l'image. ")
        #######################
    elif n == 2:
        print("\nDecoding...")
        print("Decoded message is: " + decodeText())
    else:
        raise Exception("Inserted value is incorrect!")


# Name of the image containing the secret message
global img_decode 
img_decode = "asterix_hide.png"

# Name of the image where you want ot hide your message
global img_encode
img_encode = "asterix_encode.png"

# Name of the original image with no secret message
global img_origin
img_origin = "asterix.png"



steganography()



