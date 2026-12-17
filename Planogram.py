



import streamlit as st
import streamlit.components.v1 as components
import time


def speak(message):
    components.html(f"""
        <script>
            var msg = new SpeechSynthesisUtterance("{message}");
            msg.rate = 0.9;
            msg.pitch = 1;
            msg.volume = 1;
            window.speechSynthesis.speak(msg);
        </script>
    """, height=0)


def app():

    st.markdown(
        "<h1 style='text-align: center; color: #1e3a8a; font-size: 3rem;'>📊 PLANOGRAM COMPLIANCE</h1>",
        unsafe_allow_html=True
    )

    if 'monitoring_data' not in st.session_state:
        st.error("🚫 Monitoring must be running first!")
        st.stop()

    if 'last_audio_alert' not in st.session_state:
        st.session_state.last_audio_alert = 0

    raw_counts = st.session_state.monitoring_data.get('counts', {})

    # COCO class names
    coco_classes = [
        "Person","Bicycle","Car","Motorbike","Aeroplane","Bus","Train","Truck","Boat","Traffic Light",
        "Fire Hydrant","Stop Sign","Parking Meter","Bench","Bird","Cat","Dog","Horse","Sheep","Cow",
        "Elephant","Bear","Zebra","Giraffe","Backpack","Umbrella","Handbag","Tie","Suitcase","Frisbee",
        "Skis","Snowboard","Sports Ball","Kite","Baseball Bat","Baseball Glove","Skateboard","Surfboard","Tennis Racket","Bottle",
        "Wine Glass","Cup","Fork","Knife","Spoon","Bowl","Banana","Apple","Sandwich","Orange",
        "Broccoli","Carrot","Hot Dog","Pizza","Donut","Cake","Chair","Sofa","Potted Plant","Bed",
        "Dining Table","Toilet","TV","Laptop","Mouse","Remote","Keyboard","Cell Phone","Microwave","Oven",
        "Toaster","Sink","Refrigerator","Book","Clock","Vase","Scissors","Teddy Bear","Hair Dryer","Toothbrush"
    ]

    # Convert IDs → names
    clean_counts = {}

    for key, count in raw_counts.items():
        class_id = int(float(key))
        count = int(float(count))

        if count > 0 and class_id < len(coco_classes):
            name = coco_classes[class_id]
            clean_counts[name] = count

    # Webcam display
    if clean_counts:
        webcam_text = ", ".join(
            [f"{name}({count})" for name, count in clean_counts.items()]
        )
    else:
        webcam_text = "None"

    st.markdown(f"### 📷 WEBCAM: {webcam_text}")

    # Misplaced logic (highest count = correct)
    total_misplaced = 0
    misplaced_item_name = None
    misplaced_item_count = 0

    if len(clean_counts) <= 1:
        total_misplaced = 0
    else:
        correct_item = max(clean_counts.items(), key=lambda x: x[1])

        for name, count in clean_counts.items():
            if name != correct_item[0]:
                total_misplaced += count
                misplaced_item_name = name
                misplaced_item_count = count

    # Display
    st.markdown(f"### 📦 Misplaced Count: {total_misplaced}")

    if total_misplaced > 0:
        st.markdown(f"### 🍟 Misplaced Item: {misplaced_item_name} ({misplaced_item_count})")
    else:
        st.markdown("### 🍟 Misplaced Item: None")

    st.markdown("### 📍 Shelf: A1")

    current_time = time.time()

    # Alert system
    if total_misplaced > 0:

        message = f"Shelf A1 has {misplaced_item_count} {misplaced_item_name} misplaced"

        if (current_time - st.session_state.last_audio_alert) > 12:
            speak(message)
            st.session_state.last_audio_alert = current_time

    else:
        if st.session_state.last_audio_alert != 0:
            speak("Shelf A1 Perfect")
            st.session_state.last_audio_alert = 0

        st.markdown("### ✅ Shelf A1 Perfect")

















