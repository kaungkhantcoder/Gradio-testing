import gradio as gr
import tensorflow as tf
import numpy as np
from PIL import Image

model = tf.keras.models.load_model('model.h5')

def recognize_digit(data):
    image = data["composite"]

    if image is not None:
        if image.ndim == 3 and image.shape[-1] == 4:
            image = image[:, :, 0]

        image = Image.fromarray(image.astype("uint8")).convert("L")
        image = image.resize((28, 28))

        image_array = np.array(image)
        image_array = image_array.reshape((1, 28, 28, 1)).astype("float32") / 255.0

        prediction = model.predict(image_array)
        return {str(i): float(prediction[0][i]) for i in range(10)}
    else:
        return None

iface = gr.Interface(
  fn = recognize_digit,
  inputs=gr.Sketchpad(type="numpy"),
  outputs=gr.Label(num_top_classes=10),
  live=True
)

iface.launch()
