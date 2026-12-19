
from app.services.screenshot_service import ScreenshotService


def main():

    service = ScreenshotService()

    image_path = service.capture()

    print("Screenshot captured:", image_path)

    resized_path = service.resize(image_path)

    print("Processed image:", resized_path)


if __name__ == "__main__":
    main()
