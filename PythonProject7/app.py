import cv2
import pytesseract
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google_auth_oauthlib.flow import InstalledAppFlow

# 1. Setup Google Drive API
SCOPES = ['https://www.googleapis.com/auth/drive.file']


def get_gdrive_service():
    flow = InstalledAppFlow.from_client_secrets_file('client_secrets.json', SCOPES)
    creds = flow.run_local_server(port=0)
    return build('drive', 'v3', credentials=creds)


def process_and_upload(image_path):
    # 2. Load Image and Extract Text (OCR)
    img = cv2.imread(image_path)
    # This converts the visual image into a string of text
    extracted_text = pytesseract.image_to_string(img)

    # 3. Save to a local text file
    text_filename = "detected_output.txt"
    with open(text_filename, "w") as f:
        f.write(extracted_text)

    # 4. Upload to Google Drive
    service = get_gdrive_service()
    file_metadata = {'name': 'Object_Detection_Text.txt'}
    media = MediaFileUpload(text_filename, mimetype='text/plain')

    file = service.files().create(body=file_metadata, media_body=media, fields='id').execute()
    print(f"File uploaded successfully. File ID: {file.get('id')}")

# Run it
# process_and_upload('your_image.jpg')