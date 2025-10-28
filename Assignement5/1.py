def verse(animal, sound):
    print("Old MacDonald had a farm, Ee-igh, Ee-igh, Oh!")
    print("And on that farm he had a " + animal + ", Ee-igh, Ee-igh, Oh!")
    print("With a " + sound + ", " + sound + " here" + " and a " + sound + ", " + sound + " there")
    print("Here a " + sound + ", there a " + sound + " everywhere a " + sound + ", " + sound)
    print("Old MacDonald had a farm, Ee-igh, Ee-igh, Oh!\n")

def main():
    verse("cow", "moo")
    verse("pig", "oink")
    verse("duck", "quack")
    verse("sheep", "baa")
    verse("horse", "neigh")

main()

