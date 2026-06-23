def display_places():
    print("\nHere is a list of places you might enjoy:")
    print("1. Beach")
    print("2. Theme Park")
    print("3. Temple")
    print("4. Hotels")
    print("5. Exhibition")
    print("6. Church")
    print("7. Zoo")
    print("8. Shopping Mall")
    print("\n")


def get_place_details(place):
    # Data for each place including reviews and ratings
    places_info = {
        "beach": {
            "name": "Sunny Beach",
            "address": "123 Ocean Drive, Miami, FL",
            "location": "Miami, Florida",
            "description": "A beautiful sandy beach with clear waters. Great for swimming and sunbathing.",
            "activities": "Swimming, Beach Volleyball, Surfing",
            "reviews": [
                "The beach is amazing! Great place to relax and swim. – John",
                "Lovely beach with clear waters. Highly recommend! – Emma"
            ],
            "rating": 4
        },

        "theme park": {
            "name": "Adventure Land",
            "address": "456 Thrill Road, Orlando, FL",
            "location": "Orlando, Florida",
            "description": "A family-friendly theme park with roller coasters, water rides, and more.",
            "activities": "Roller Coasters, Water Rides, Parades",
            "reviews": [
                "The roller coasters are fantastic! My kids loved it. – Alex",
                "The best theme park I've ever visited! So much fun. – Sophie"
            ],
            "rating": 5
        },

        "temple": {
            "name": "Golden Temple",
            "address": "Amritsar, Punjab",
            "location": "Amritsar, India",
            "description": "A spiritual place and the holiest shrine of Sikhism, known for its golden structure.",
            "activities": "Meditation, Prayers, Sightseeing",
            "reviews": [
                "A truly peaceful and spiritual experience. – Arjun",
                "Beautiful architecture and peaceful environment. A must-visit. – Priya"
            ],
            "rating": 5
        },

        "hotels": {
            "name": "Seaside Resort",
            "address": "789 Resort Road, Malibu, CA",
            "location": "Malibu, California",
            "description": "A luxury hotel by the sea with exquisite views and world-class amenities.",
            "activities": "Swimming, Spa, Fine Dining",
            "reviews": [
                "A fantastic experience! The ocean view is breathtaking. – Olivia",
                "Great service, beautiful location. Perfect for a weekend getaway. – Liam"
            ],
            "rating": 4
        },

        "exhibition": {
            "name": "Art Expo",
            "address": "123 Culture Street, New York, NY",
            "location": "New York, USA",
            "description": "A modern art exhibition showcasing contemporary and abstract art from global artists.",
            "activities": "Art Viewing, Workshops, Gallery Tours",
            "reviews": [
                "Incredible exhibition, the art is mind-blowing. – Zoe",
                "A great way to explore modern art. I loved the interactive workshops. – Ethan"
            ],
            "rating": 4
        },

        "church": {
            "name": "St. Peter's Basilica",
            "address": "Vatican City",
            "location": "Vatican City, Rome, Italy",
            "description": "A famous Renaissance church in Vatican City, known for its large dome and history.",
            "activities": "Sightseeing, Prayers",
            "reviews": [
                "A must-see in Rome! The architecture is stunning. – Maria",
                "A peaceful and awe-inspiring visit. – Luca"
            ],
            "rating": 5
        },

        "zoo": {
            "name": "Safari Zoo",
            "address": "456 Animal Park, Nairobi, Kenya",
            "location": "Nairobi, Kenya",
            "description": "A zoo featuring wildlife and exotic animals from Africa and beyond.",
            "activities": "Wildlife Viewing, Safari Rides",
            "reviews": [
                "Fantastic zoo with so many exotic animals. Loved the safari rides! – Sam",
                "An amazing experience, the animals look healthy and well-cared for. – Emma"
            ],
            "rating": 4
        },

        "shopping mall": {
            "name": "Global Mall",
            "address": "789 Shopping Blvd, Los Angeles, CA",
            "location": "Los Angeles, California",
            "description": "A large shopping mall with various stores, entertainment, and dining options.",
            "activities": "Shopping, Dining, Movies",
            "reviews": [
                "Perfect place to shop and relax. The food court is awesome. – Mike",
                "Great mall, tons of stores, and amazing food. – Grace"
            ],
            "rating": 3
        }
    }

    # Return the details based on user input
    place = place.lower()

    if place in places_info:
        info = places_info[place]

        print(f"\nDetails for {info['name']} ({place.title()}):")
        print(f"Address: {info['address']}")
        print(f"Location: {info['location']}")
        print(f"Description: {info['description']}")
        print(f"Popular Activities: {info['activities']}")

        print("\nReviews:")
        for review in info['reviews']:
            print(f"- {review}")

        print("\nRating: " + "★" * info['rating'] + "☆" * (5 - info['rating']))

    else:
        print("Sorry, we don't have information for the place you requested.")


def main():
    print("----- Welcome to the Summer Vacation Information System -----")

    while True:
        display_places()

        # Asking user for input
        place = input("Enter a place to get more details (or type 'exit' to quit): ")

        if place.lower() == "exit":
            print("Hope you enjoyed your trip! Have a great time!")
            break
        else:
            get_place_details(place)


if __name__ == "__main__":
    main()