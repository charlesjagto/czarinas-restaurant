"""Single source of truth for the menu.

Every dish on the site — menu page, featured section, structured data —
comes from this file. Edit names, prices, and descriptions here only.
Prices are in Philippine pesos (whole numbers).
"""

MENU = [
    {
        "name": "Starters",
        "slug": "starters",
        "items": [
            {
                "name": "Calamares Fritos",
                "price": 320,
                "description": "Crisp-fried squid rings with garlic aioli and spiced vinegar.",
                "image": "starters/Calamares_Fritos.webp",
            },
            {
                "name": "Cza Cza Crispy Spring Rolls",
                "price": 260,
                "description": "Golden lumpia of minced pork and vegetables with sweet chili dip.",
                "image": "starters/Cza_Cza_Crispy_Spring_Rolls.webp",
            },
            {
                "name": "Mini Okay",
                "price": 240,
                "description": "Bite-sized shrimp okoy fritters with a punchy vinegar dip.",
                "image": "starters/Mini_Okay.webp",
            },
            {
                "name": "Soft Rolls & Homemade Dips",
                "price": 280,
                "description": "Warm house-baked rolls with a trio of homemade dips.",
                "image": "starters/Soft Rolls_&_Homemade_Dips.webp",
            },
            {
                "name": "Tita Chips Platter",
                "price": 295,
                "description": "A shareable platter of kamote, taro, and banana chips.",
                "image": "starters/Tita_Chips_Platter.webp",
            },
        ],
    },
    {
        "name": "Salads",
        "slug": "salads",
        "items": [
            {
                "name": "Czarina's Salad",
                "price": 340,
                "description": "Garden greens, kesong puti, candied nuts, and calamansi vinaigrette.",
                "image": "salads/Czarina_s Salad.webp",
            },
            {
                "name": "Lumpiang Sariwa Roll Ups",
                "price": 295,
                "description": "Fresh vegetable rolls draped in sweet garlic-peanut sauce.",
                "image": "salads/Lumpiang_Sariwa_Roll_Ups.webp",
            },
        ],
    },
    {
        "name": "Pizzas",
        "slug": "pizzas",
        "items": [
            {
                "name": "Cza's Hawaiian Pizza",
                "price": 495,
                "description": "Sweet pineapple, smoked ham, and mozzarella on a thin crust.",
                "image": "pizzas/Czas_Hawaiian_Pizza.webp",
            },
            {
                "name": "Mestiza Pizza",
                "price": 545,
                "description": "Kesong puti, tomatoes, and basil over a creamy garlic base.",
                "image": "pizzas/Mestiza_Pizza.webp",
            },
            {
                "name": "Cziczig Pizza",
                "price": 565,
                "description": "Sizzling sisig on a crisp crust with chili and calamansi mayo.",
                "image": "pizzas/Cziczig_Pizza.webp",
            },
        ],
    },
    {
        "name": "Mains",
        "slug": "mains",
        "items": [
            {
                "name": "Bagnet Binagoongan Pistachio Kare Kare",
                "price": 890,
                "description": "Crispy bagnet glazed in binagoongan over pistachio kare-kare sauce.",
                "image": "mains/Bagnet_Binagoongan_Pistachio_Kare_Kare.webp",
            },
            {
                "name": "Bistek Beef Belly",
                "price": 680,
                "description": "Slow-cooked beef belly in calamansi-soy bistek with charred onions.",
                "image": "mains/Bistek_Beef_Belly.webp",
                "featured": True,
            },
            {
                "name": "Crispy Tadyang Pares",
                "price": 750,
                "description": "Crispy beef ribs with sweet-savory pares broth and garlic rice.",
                "image": "mains/Crispy_Tadyang_Pares.webp",
            },
            {
                "name": "Czarina's Pistachio Kare Kare",
                "price": 920,
                "description": "Our signature — oxtail kare-kare reimagined with roasted pistachio sauce.",
                "image": "mains/Czarinas_Pistachio_Kare_Kare.webp",
                "featured": True,
            },
            {
                "name": "Cziczig!",
                "price": 495,
                "description": "Czarina's take on sizzling sisig — smoky, tangy, crowned with egg.",
                "image": "mains/Cziczig!.webp",
            },
            {
                "name": "Fried Pomfret Fish",
                "price": 620,
                "description": "Whole pomfret fried crisp, with ensalada and toyomansi.",
                "image": "mains/Fried_Pomfret_Fish.webp",
            },
            {
                "name": "Fried Pork & Chicken Adobo",
                "price": 560,
                "description": "Twice-cooked adobo, fried crisp then glazed in its own sauce.",
                "image": "mains/Fried_Pork_&_Chicken_Adobo.webp",
            },
            {
                "name": "Fried Sinigang na Salmon",
                "price": 625,
                "description": "Crisp salmon belly with tamarind sinigang broth poured tableside.",
                "image": "mains/Fried_Sinigang_na_Salmon.webp",
                "featured": True,
            },
            {
                "name": "Ginataang Batangas Caldereta",
                "price": 695,
                "description": "Batangas-style beef caldereta simmered rich in coconut cream.",
                "image": "mains/Ginataang_Batangas_Caldereta.webp",
            },
            {
                "name": "Pepper Steak and Gravy Fried Rice Bowl",
                "price": 485,
                "description": "Tender pepper steak piled over gravy fried rice.",
                "image": "mains/Pepper_Steak_and_Gravy_Fried_Rice_Bowl.webp",
            },
            {
                "name": "Pork Pata Kan-dios",
                "price": 795,
                "description": "Fall-off-the-bone pork pata in a bright, sour kansi-style broth.",
                "image": "mains/Pork_Pata_Kan_dios.webp",
            },
            {
                "name": "Seared Salmon Florentine",
                "price": 745,
                "description": "Pan-seared salmon on creamed spinach with garlic butter.",
                "image": "mains/Seared_Salmon_Florentine.webp",
            },
            {
                "name": "Sinuam na Lamang Dagat sa Monggo",
                "price": 565,
                "description": "Seafood medley simmered with mung beans, ginger, and chili leaves.",
                "image": "mains/Sinuam_Lamang_Dagat_sa_Mongo.webp",
            },
            {
                "name": "Spring Chicken Inasal",
                "price": 595,
                "description": "Half spring chicken grilled inasal-style with atchara and garlic rice.",
                "image": "mains/Spring_Chicken_Inasal.webp",
            },
            {
                "name": "Sweet and Sour Pork Crispy Pata",
                "price": 895,
                "description": "Crispy pata tossed in a bright sweet-and-sour glaze.",
                "image": "mains/Sweet_and_Sour_Pork_Crispy_Pata.webp",
            },
            {
                "name": "Thick Cut Pork Belly Inasal w/ Ensalada",
                "price": 565,
                "description": "Char-grilled pork belly inasal with green mango ensalada.",
                "image": "mains/Thick_Cut_Pork_Belly_Inasal_w_Ensalada.webp",
            },
        ],
    },
    {
        "name": "Pasta & Noodles",
        "slug": "pasta",
        "items": [
            {
                "name": "Aglio Oglio GML",
                "price": 425,
                "description": "Garlic-forward aglio e olio with gambas, mushrooms, and leeks.",
                "image": "pastanoodles/Aglio_Oglio_GML.webp",
            },
            {
                "name": "Bagnet Carbonara",
                "price": 465,
                "description": "Silky carbonara finished with crispy bagnet bits.",
                "image": "pastanoodles/Bagnet_Carbonara.webp",
            },
            {
                "name": "Pistachio Cream Pesto Pasta",
                "price": 445,
                "description": "Basil pesto lifted with our house pistachio cream.",
                "image": "pastanoodles/Pistachio_Cream_Pesto_Pasta.webp",
            },
            {
                "name": "Mixed Noodle Palabok",
                "price": 395,
                "description": "Classic palabok sauce over a duo of noodles, chicharrón, and egg.",
                "image": "pastanoodles/Mixed_Noodle_Palabok.webp",
            },
            {
                "name": "Pinoy Spaghetti & Fried Chicken",
                "price": 365,
                "description": "Sweet-style spaghetti with crispy fried chicken — a Filipino favorite.",
                "image": "pastanoodles/Pinoy_Spaghetti_&_Fried_Chicken.webp",
            },
        ],
    },
    {
        "name": "All-Day Brunch",
        "slug": "brunch",
        "items": [
            {
                "name": "Asuhos Silog",
                "price": 325,
                "description": "Crispy whiting fish with garlic rice and sunny eggs.",
                "image": "brunch/Asuhos_Silog.webp",
            },
            {
                "name": "Bibingka French Toast",
                "price": 295,
                "description": "Brioche french toast, bibingka-style — salted egg, cheese, coconut.",
                "image": "brunch/Bibingka_French_Toast.webp",
            },
            {
                "name": "Chicken Adobo Pastil Silog",
                "price": 345,
                "description": "Shredded adobo pastil over rice with a soft egg.",
                "image": "brunch/Chicken_Adobo_Pastil_Silog.webp",
            },
            {
                "name": "Longga Krapow Silog",
                "price": 335,
                "description": "House longganisa stir-fried krapow-style with basil and chili.",
                "image": "brunch/Longga_Krapow_Silog.webp",
            },
            {
                "name": "Puto Pancake",
                "price": 275,
                "description": "Fluffy puto-inspired pancakes with salted coconut caramel.",
                "image": "brunch/Puto_Pancake.webp",
            },
            {
                "name": "Tapsilog",
                "price": 365,
                "description": "Marinated beef tapa, garlic rice, and sunny eggs.",
                "image": "brunch/Tapsilog.webp",
            },
        ],
    },
]


def get_menu():
    return MENU


def get_featured():
    """Dishes highlighted on the home page, in menu order."""
    return [
        item
        for category in MENU
        for item in category["items"]
        if item.get("featured")
    ]
