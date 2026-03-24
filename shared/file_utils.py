def save_file(file_content, file_path):
    with open(file_path, "wb") as f:
        f.write(file_content)
    return file_path

def read_file(file_path):
    with open(file_path, "rb") as f:
        return f.read()
