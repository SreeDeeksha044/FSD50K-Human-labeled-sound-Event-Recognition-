from flask import Flask, render_template, request, send_from_directory
from pydub import AudioSegment
from openpyxl import Workbook, load_workbook
import os
import time

app = Flask(__name__)

# MAIN UPLOAD FOLDER
UPLOAD_FOLDER = "uploads"

# INPUT FOLDER
INPUT_FOLDER = os.path.join(
    UPLOAD_FOLDER,
    "input"
)

# OUTPUT FOLDERS
OVERLAP_FOLDER = os.path.join(
    UPLOAD_FOLDER,
    "overlap"
)

NONOVERLAP_FOLDER = os.path.join(
    UPLOAD_FOLDER,
    "nonoverlap"
)

# CREATE REQUIRED FOLDERS
os.makedirs(INPUT_FOLDER, exist_ok=True)

os.makedirs(OVERLAP_FOLDER, exist_ok=True)

os.makedirs(NONOVERLAP_FOLDER, exist_ok=True)

# METADATA EXCEL FILE
metadata_file = "metadata.xlsx"

# FFMPEG PATH
AudioSegment.converter = r"C:\ffmpeg-8.1-essentials_build\ffmpeg-8.1-essentials_build\bin\ffmpeg.exe"

AudioSegment.ffprobe = r"C:\ffmpeg-8.1-essentials_build\ffmpeg-8.1-essentials_build\bin\ffprobe.exe"

# CREATE EXCEL FILE IF NOT EXISTS
if not os.path.exists(metadata_file):

    workbook = Workbook()

    sheet = workbook.active

    sheet.title = "metadata"

    # HEADER
    sheet.append([
        "mixture_path",
        "speaker_labels",
        "num_speakers",
        "source_files",
        "overlap_type"
    ])

    workbook.save(metadata_file)

# HOME PAGE
@app.route("/")
def index():

    return render_template("index.html")

# SERVE AUDIO FILES
@app.route("/audio/<path:filename>")
def serve_audio(filename):

    return send_from_directory(
        UPLOAD_FOLDER,
        filename
    )


# MERGE AUDIO
@app.route("/merge", methods=["POST"])
def merge_audio():

    # GET FILES
    file1 = request.files["audio1"]

    file2 = request.files["audio2"]

    # CHECK FILES UPLOADED
    if file1.filename == "" or file2.filename == "":

        return "Please upload both audio files"

    # CHECK WAV FORMAT
    if not file1.filename.lower().endswith(".wav") or \
       not file2.filename.lower().endswith(".wav"):

        return "Only .wav files are allowed"

    # GET MERGE TYPE
    merge_type = request.form["merge_type"]

    # SAVE INPUT FILES
    input1_path = os.path.join(
        INPUT_FOLDER,
        file1.filename
    )

    input2_path = os.path.join(
        INPUT_FOLDER,
        file2.filename
    )

    file1.save(input1_path)

    file2.save(input2_path)

    # LOAD AUDIOS
    audio1 = AudioSegment.from_file(input1_path)

    audio2 = AudioSegment.from_file(input2_path)

    # UNIQUE OUTPUT FILE NAME
    filename = f"merged_{int(time.time())}.wav"

    # NON OVERLAP
    if merge_type == "nonoverlap":

        merged_audio = audio1 + audio2

        output_path = os.path.join(
            NONOVERLAP_FOLDER,
            filename
        )

        overlap_type = "no_overlap"

    # OVERLAP
    else:

        merged_audio = audio1.overlay(audio2)

        output_path = os.path.join(
            OVERLAP_FOLDER,
            filename
        )

        overlap_type = "overlap"

    # EXPORT MERGED AUDIO
    merged_audio.export(
        output_path,
        format="wav"
    )

    # LOAD EXCEL FILE
    workbook = load_workbook(metadata_file)

    sheet = workbook.active

    # SPEAKER LABELS
    speaker_labels = "Speaker_1, Speaker_2"

    # FIND LAST FILLED ROW
    last_row = 1

    for row in range(sheet.max_row, 0, -1):

        value = sheet.cell(
            row=row,
            column=1
        ).value

        if value is not None:

            last_row = row

            break

    # NEXT ROW
    next_row = last_row + 1

    # WRITE DATA TO EXCEL
    sheet.cell(
        row=next_row,
        column=1
    ).value = output_path.replace("\\", "/")

    sheet.cell(
        row=next_row,
        column=2
    ).value = speaker_labels

    sheet.cell(
        row=next_row,
        column=3
    ).value = 2

    sheet.cell(
        row=next_row,
        column=4
    ).value = f"{file1.filename}, {file2.filename}"

    sheet.cell(
        row=next_row,
        column=5
    ).value = overlap_type

    # SAVE EXCEL FILE
    workbook.save(metadata_file)

    # AUDIO PATH FOR BROWSER
    audio_path = output_path.replace("\\", "/")

    audio_path = audio_path.replace(
        "uploads/",
        ""
    )

    # RETURN OUTPUT
    return render_template(
        "index.html",
        output_audio=audio_path
    )

# RUN APP
if __name__ == "__main__":
    app.run(debug=True)