
# Ex:

from abc import ABC, abstractmethod

class ImageFilter(ABC):
    @abstractmethod
    def apply(self, image_data):
        pass

# We have this class:

class OldGrayscaleFilter(ImageFilter):
    def apply(self, image_data):
        print("Applying grayscale filter (old library)")
        return "old_grayscale_data"


# and we have this other class:

class NewImageFilterLibrary:
    def process_image(self, image, filter_type):
        if filter_type == "grayscale":
            return self._apply_grayscale(image)
        elif filter_type == "sharpen":
            return self._apply_sharpen(image)
        else:
            return image

    def _apply_grayscale(self, image):
        print("Applying grayscale filter (new library)")
        return "grayscale_data"

    def _apply_sharpen(self, image):
        print("Applying sharpen filter (new library)")
        return "sharpened_data"


# the adapter would be:

class NewImageFilterAdapter(ImageFilter):
    def __init__(self, new_filter):
        self.new_filter = new_filter

    def apply(self, image_data):
        # Translate the client's request to the adaptee's method
        return self.new_filter.process_image(image_data, "grayscale")


 # Client code
def process_image(image_data, filter):
    processed_data = filter.apply(image_data)
    print(f"Processed data: {processed_data}")

### outputs:

old_filter = OldGrayscaleFilter()
process_image("image1.png", old_filter)

new_filter = NewImageFilterLibrary()
new_filter_adapter = NewImageFilterAdapter(new_filter)
process_image("image2.png", new_filter_adapter)

#  we see how the client uses the NewImageFilterAdapter (is the adapter) to the new_filter
#  so that both the old and new filter are used without needing to change existing
#  interface expectations.

