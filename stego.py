import sys
from PIL import Image

def data2binary(data):
    if isinstance(data, str):
        return ''.join([format(ord(i), "08b") for i in data])
    elif isinstance(data, bytes) or isinstance(data, bytearray):
        return [format(i, "08b") for i in data]
    elif isinstance(data, int):
        return format(data, "08b")
    else:
        raise TypeError("Desteklenmeyen veri tipi.")

def encode(image_name, secret_data, output_image):
    image = Image.open(image_name)
    new_image = image.copy()
    secret_data += "====="
    data_index = 0
    binary_secret_data = data2binary(secret_data)
    data_len = len(binary_secret_data)
    pixels = new_image.load()
    
    for y in range(new_image.size[1]):
        for x in range(new_image.size[0]):
            pixel = list(pixels[x, y])
            for i in range(3):
                if data_index < data_len:
                    pixel[i] = int(format(pixel[i], "08b")[:-1] + binary_secret_data[data_index], 2)
                    data_index += 1
            pixels[x, y] = tuple(pixel)
            if data_index >= data_len:
                break
        if data_index >= data_len:
            break
    new_image.save(output_image)

def decode(image_name):
    image = Image.open(image_name)
    binary_data = ""
    pixels = image.load()
    
    for y in range(image.size[1]):
        for x in range(image.size[0]):
            pixel = list(pixels[x, y])
            for i in range(3):
                binary_data += format(pixel[i], "08b")[-1]
                
    all_bytes = [binary_data[i: i+8] for i in range(0, len(binary_data), 8)]
    decoded_data = ""
    for byte in all_bytes:
        decoded_data += chr(int(byte, 2))
        if decoded_data[-5:] == "=====":
            break
    return decoded_data[:-5]

def main():
    if len(sys.argv) < 2:
        print("Kullanım: python stego.py [encode/decode]")
        return
        
    mode = sys.argv[1]
    
    if mode == "encode":
        img_path = input("Girdi görseli yolu (örn. resim.png): ")
        msg = input("Gizlenecek mesaj: ")
        out_path = input("Çıktı görseli yolu (örn. gizli_resim.png): ")
        encode(img_path, msg, out_path)
        print("İşlem başarılı.")
    elif mode == "decode":
        img_path = input("Çözülecek görsel yolu: ")
        print("Gizli Mesaj:", decode(img_path))
    else:
        print("Hatalı parametre.")

if __name__ == "__main__":
    main()