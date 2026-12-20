
import streamlit as st
import cv2
import tempfile
import os
from ultralytics import YOLO

st.set_page_config(page_title="CROSSGUARD AI", layout="wide")

st.title("CROSSGUARD AI")
st.subheader("AI-Powered Smart Crossing Risk Detection")
st.write("Detect Approaching Danger. Warn Before the Collision.")

uploaded_video = st.file_uploader(
    "Upload Road Video",
    type=["mp4", "avi", "mov"]
)

if uploaded_video:
    st.success("Video uploaded successfully!")
    st.video(uploaded_video)

    if st.button("Start AI Detection"):

        with tempfile.NamedTemporaryFile(
            delete=False, suffix=".mp4"
        ) as temp:
            temp.write(uploaded_video.getvalue())
            video_path = temp.name

        output_path = video_path.replace(".mp4", "_output.mp4")

        try:
            model = YOLO("yolo11n.pt")
            cap = cv2.VideoCapture(video_path)

            width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            fps = cap.get(cv2.CAP_PROP_FPS) or 25

            zone = (
                int(width * 0.25),
                int(height * 0.45),
                int(width * 0.75),
                int(height * 0.85)
            )

            writer = cv2.VideoWriter(
                output_path,
                cv2.VideoWriter_fourcc(*"mp4v"),
                fps,
                (width, height)
            )

            total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            progress = st.progress(0)
            frame_no = 0

            while True:
                ret, frame = cap.read()
                if not ret:
                    break

                results = model.track(
                    frame,
                    persist=True,
                    tracker="bytetrack.yaml",
                    conf=0.25,
                    verbose=False
                )

                persons = 0
                vehicles = 0

                x1, y1, x2, y2 = zone

                cv2.rectangle(
                    frame, (x1, y1), (x2, y2),
                    (0, 255, 255), 2
                )

                for result in results:
                    for box in result.boxes:
                        cls = int(box.cls[0])
                        bx1, by1, bx2, by2 = map(
                            int, box.xyxy[0]
                        )

                        cx = (bx1 + bx2) // 2
                        cy = (by1 + by2) // 2

                        inside = (
                            x1 <= cx <= x2 and
                            y1 <= cy <= y2
                        )

                        if cls == 0:
                            label = "Person"
                            if inside:
                                persons += 1
                        elif cls in [2, 3, 5, 7]:
                            label = "Vehicle"
                            if inside:
                                vehicles += 1
                        else:
                            continue

                        cv2.rectangle(
                            frame, (bx1, by1), (bx2, by2),
                            (0, 255, 0), 2
                        )

                        cv2.putText(
                            frame, label, (bx1, by1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.6, (0, 255, 0), 2
                        )

                if persons > 0 and vehicles > 0:
                    status = "HIGH RISK"
                    color = (0, 0, 255)
                elif persons > 0 or vehicles > 0:
                    status = "CAUTION"
                    color = (0, 165, 255)
                else:
                    status = "CLEAR"
                    color = (0, 255, 0)

                cv2.putText(
                    frame, status, (30, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1.2, color, 3
                )

                writer.write(frame)
                frame_no += 1

                if total > 0:
                    progress.progress(
                        min(frame_no / total, 1.0)
                    )

            cap.release()
            writer.release()

            st.success("AI processing completed!")

            st.subheader("Processed Video")

            with open(output_path, "rb") as output:
                st.video(output.read())

            with open(output_path, "rb") as output:
                st.download_button(
                    "Download Processed Video",
                    output,
                    file_name="CROSSGUARD_AI_Result.mp4"
                )

        except Exception as e:
            st.error(f"Error during processing: {e}")

        finally:
            if os.path.exists(video_path):
                os.remove(video_path)
