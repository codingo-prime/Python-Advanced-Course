# Binary Files


# with open("image.jpg", "rb") as f:
#     data = f.read()
#     print(type(data))
#     print(len(data))
#     print(data[:20])


# with open("image.jpg", "rb") as f:
#     header = f.read(10)
#     print(header.hex())




# with open("image.jpg", "rb") as src:
#     data = src.read()

# with open("copy.jpg", "wb") as dst:
#     dst.write(data)

# print("The image was copied successfully!")



# with open("image.jpg", "rb") as f:
#     original = f.read()

# smaller = original[:len(original)//2]

# with open("small_photo.jpg", "wb") as f:
#     f.write(smaller)
    
# print("The image has become smaller!")


# with open("video.mp4", "rb") as f:
#     video_data = f.read()

# with open("combined.bin", "ab") as f:
#     f.write(video_data)
#     f.write(b"END_OF_VIDEO")



# def detect_file_type(filename):
#     with open(filename, "rb") as f:
#         header = f.read(8)
        
#         if header.startswith(b'\xff\xd8\xff'):
#             return "JPEG"
#         elif header.startswith(b'\x89PNG\r\n\x1a\n'):
#             return "PNG"
#         elif header.startswith(b'GIF87a') or header.startswith(b'GIF89a'):
#             return "GIF"
#         elif header.startswith(b'%PDF'):
#             return "PDF"
#         elif header.startswith(b'PK'):
#             return "ZIP ir Office file"
#         else:
#             return "Unspecified"
    

# print(detect_file_type("image.jpg"))
# print(detect_file_type("document.pdf"))
# print(detect_file_type("song.mp3"))



# text = "\nسلام دنیا".encode("utf-8")
# with open("image.jpg", "rb") as f:
#     image = f.read()

# with open("my_package.bin", "wb") as f:
#     f.write(len(text).to_bytes(4, "big"))
#     f.write(text)
#     f.write(len(image).to_bytes(8, "big"))
#     f.write(image)
    
# print("Package created!")


# with open("my_package.bin", "rb") as f:
#     text_len = int.from_bytes(f.read(4), "big")
#     text = f.read(text_len).decode("utf-8")
    
#     image_len = int.from_bytes(f.read(8), "big")
#     image = f.read(image_len)

#     with open("extracted.jpg", "wb") as img:
#         img.write(image)
    
# print("Extracted text:")
# print(text)
# print("The photo was also extracted!")