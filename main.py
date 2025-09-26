import turtle

# Ekranımızı (çizim alanını) oluşturuyoruz / Create the drawing screen
drawing_board = turtle.Screen()

# Arka plan rengini kırmızı yapıyoruz / Set background color to red
drawing_board.bgcolor("red")

# Ekranın başlığını ayarlıyoruz / Set the title of the screen
drawing_board.title("PYTHON TURTLE // STAR")

# Bir turtle (kaplumbağa) nesnesi oluşturuyoruz / Create a turtle instance
turtle_instance = turtle.Turtle()

# 5 kez tekrarlıyoruz (çünkü yıldızın 5 köşesi var)
# Repeat 5 times (because a star has 5 corners)
for i in range(5):
    # 72° normalde beşgenin iç açısı (360/5 = 72)
    # yıldız çizebilmek için bu açının 2 katı kadar dönüyoruz: 72*2 = 144
    # 72° is the angle for a pentagon (360/5 = 72)
    # to draw a star we turn twice that angle: 72*2 = 144
    turtle_instance.left(144)

    # 100 birim ileri git / Move forward 100 units
    turtle_instance.forward(100)

# Çizim işlemini bitiriyoruz / Finish drawing
turtle.done()

