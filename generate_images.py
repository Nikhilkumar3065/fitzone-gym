from pathlib import Path
from PIL import Image, ImageDraw


# Image output folder

BASE_DIR = Path(__file__).resolve().parent

IMAGE_DIR = BASE_DIR / "assets" / "images"

IMAGE_DIR.mkdir(parents=True, exist_ok=True)


# Create a gym background

def create_background():

    image = Image.new("RGB", (1200, 900), "#e8f1eb")

    draw = ImageDraw.Draw(image)

    # Wall
    draw.rectangle(
        (0, 0, 1200, 620),
        fill="#dce8df"
    )

    # Floor
    draw.rectangle(
        (0, 620, 1200, 900),
        fill="#43564b"
    )

    # Windows
    for x in [80, 370, 660, 950]:

        draw.rounded_rectangle(
            (x, 70, x + 180, 350),
            radius=12,
            fill="#b8d9df",
            outline="#ffffff",
            width=10
        )

        draw.line(
            (x + 90, 75, x + 90, 345),
            fill="#ffffff",
            width=6
        )

        draw.line(
            (x + 5, 210, x + 175, 210),
            fill="#ffffff",
            width=6
        )

    # Wall accent
    draw.rectangle(
        (0, 410, 1200, 465),
        fill="#356a36"
    )

    # Floor lines
    for y in range(650, 900, 70):

        draw.line(
            (0, y, 1200, y),
            fill="#596e60",
            width=3
        )

    return image


# Draw a dumbbell

def draw_dumbbell(draw, x, y):

    draw.rounded_rectangle(
        (x, y + 35, x + 170, y + 65),
        radius=8,
        fill="#8e9e96"
    )

    draw.rounded_rectangle(
        (x, y, x + 45, y + 100),
        radius=12,
        fill="#18292d"
    )

    draw.rounded_rectangle(
        (x + 125, y, x + 170, y + 100),
        radius=12,
        fill="#18292d"
    )


# Strength training illustration

def create_strength():

    image = create_background()

    draw = ImageDraw.Draw(image)

    # Squat rack
    for x in [200, 610]:

        draw.rectangle(
            (x, 220, x + 35, 750),
            fill="#263b31"
        )

    draw.rectangle(
        (200, 220, 645, 255),
        fill="#263b31"
    )

    # Barbell
    draw.rounded_rectangle(
        (100, 415, 740, 445),
        radius=8,
        fill="#aebcb4"
    )

    for x in [125, 165, 635, 675]:

        draw.rounded_rectangle(
            (x, 365, x + 35, 495),
            radius=10,
            fill="#18292d"
        )

    # Weight bench
    draw.rounded_rectangle(
        (315, 580, 530, 635),
        radius=15,
        fill="#356a36"
    )

    draw.line(
        (360, 630, 330, 785),
        fill="#18292d",
        width=25
    )

    draw.line(
        (480, 630, 510, 785),
        fill="#18292d",
        width=25
    )

    # Dumbbell rack
    draw.rectangle(
        (800, 550, 1100, 575),
        fill="#263b31"
    )

    draw.rectangle(
        (800, 720, 1100, 745),
        fill="#263b31"
    )

    draw.rectangle(
        (810, 550, 830, 790),
        fill="#18292d"
    )

    draw.rectangle(
        (1070, 550, 1090, 790),
        fill="#18292d"
    )

    draw_dumbbell(draw, 850, 450)
    draw_dumbbell(draw, 850, 620)

    return image


# Cardio training illustration

def create_cardio():

    image = create_background()

    draw = ImageDraw.Draw(image)

    for x in [80, 440, 800]:

        # Treadmill base
        draw.rounded_rectangle(
            (x, 700, x + 280, 780),
            radius=20,
            fill="#18292d"
        )

        # Running belt
        draw.rounded_rectangle(
            (x + 20, 710, x + 260, 750),
            radius=10,
            fill="#677c70"
        )

        # Supporting frame
        draw.line(
            (x + 220, 720, x + 240, 370),
            fill="#263b31",
            width=25
        )

        # Control screen
        draw.rounded_rectangle(
            (x + 130, 330, x + 280, 420),
            radius=15,
            fill="#18292d"
        )

        draw.rounded_rectangle(
            (x + 150, 345, x + 260, 390),
            radius=8,
            fill="#82c9b5"
        )

        # Handles
        draw.line(
            (x + 150, 455, x + 290, 455),
            fill="#263b31",
            width=20
        )

    return image


# Yoga and mobility illustration

def create_mobility():

    image = create_background()

    draw = ImageDraw.Draw(image)

    colors = [
        "#82c9b5",
        "#d0ab6c",
        "#a8aed8"
    ]

    # Exercise mats
    for x, color in zip([100, 450, 800], colors):

        draw.rounded_rectangle(
            (x, 600, x + 250, 820),
            radius=20,
            fill=color
        )

        draw.ellipse(
            (x + 25, 570, x + 100, 645),
            fill="#18292d"
        )

    # Exercise balls
    draw.ellipse(
        (70, 410, 260, 600),
        fill="#6f9c83"
    )

    draw.ellipse(
        (930, 410, 1110, 590),
        fill="#b6c8dc"
    )

    return image


# Generate regular images

strength = create_strength()

strength.save(
    IMAGE_DIR / "strength.jpg",
    quality=88,
    optimize=True
)

cardio = create_cardio()

cardio.save(
    IMAGE_DIR / "cardio.jpg",
    quality=88,
    optimize=True
)

mobility = create_mobility()

mobility.save(
    IMAGE_DIR / "mobility.jpg",
    quality=88,
    optimize=True
)


# Generate intentionally oversized hero image

hero = strength.resize(
    (3600, 2700),
    Image.Resampling.LANCZOS
)

# Add texture so the JPEG remains above 2 MB.
# This is intentional for website health-check testing.

noise = Image.effect_noise(
    hero.size,
    32
).convert("RGB")

hero = Image.blend(
    hero,
    noise,
    0.30
)

hero_path = IMAGE_DIR / "hero.jpg"

hero.save(
    hero_path,
    quality=100,
    subsampling=0
)


# Verify generated images

print("\nFitZone Gym images generated successfully!\n")

for image_path in sorted(IMAGE_DIR.glob("*.jpg")):

    size_mb = image_path.stat().st_size / (1024 * 1024)

    print(f"{image_path.name}: {size_mb:.2f} MB")


# Verify intentional oversized image

if hero_path.stat().st_size > 2 * 1024 * 1024:

    print("\nPASS: Oversized hero image is above 2 MB.")

else:

    print("\nWARNING: Hero image is below 2 MB.")