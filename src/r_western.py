from lib import R, S, null

R("pancakes", "western", "donut", "بان كيك أمريكي", "Fluffy Pancakes", 20, 4, 1,
  [(1.5, "cup", "دقيق", "flour"), (2, "tbsp", "سكر", "sugar"), (2, "tsp", "بيكنج باودر", "baking powder"), (1.25, "cup", "حليب", "milk"), (1, "pc", "بيضة", "egg"),
   (3, "tbsp", "زبدة مذابة", "melted butter"), (1, "pinch", "ملح", "salt")],
  [S("اخلطي الجاف في وعاء، والحليب والبيضة والزبدة في وعاء آخر.", "Mix the dry ingredients in one bowl and the milk, egg and butter in another."),
   S("اجمعيهما وقلّبي بخفة؛ وجود كتل صغيرة لا بأس به.", "Combine with a light hand; a few lumps are fine."),
   S("صبّي ربع كوب على مقلاة مدهونة متوسطة الحرارة، واقلبيها حين تظهر الفقاعات.", "Pour quarter cups onto a greased medium pan and flip when bubbles appear.", 2),
   S("قدّميها مع العسل أو الفواكه.", "Serve with honey or fruit.")], tags=["quick"])

R("crepes-nutella", "western", "roll", "كريب بالنوتيلا", "Nutella Crêpes", 25, 4, 1,
  [(1, "cup", "دقيق", "flour"), (2, "pc", "بيض", "eggs"), (1.25, "cup", "حليب", "milk"), (2, "tbsp", "زبدة مذابة", "melted butter"), (1, "tbsp", "سكر", "sugar"),
   (0.5, "cup", "نوتيلا", "Nutella"), (2, "pc", "موز", "bananas")],
  [S("اخفقي الدقيق والبيض والحليب والزبدة والسكر حتى ينعم، واتركيه يرتاح.", "Whisk the flour, eggs, milk, butter and sugar until smooth and rest.", 10),
   S("صبّي طبقة رقيقة في مقلاة ساخنة ووزّعيها، واقلبيها بعد أن تحمرّ.", "Swirl a thin layer into a hot pan and flip once golden.", 1),
   S("افردي النوتيلا وشرائح الموز واطويها.", "Spread with Nutella and banana slices and fold.")])

R("waffles", "western", "cookie", "وافل", "Belgian Waffles", 25, 4, 1,
  [(2, "cup", "دقيق", "flour"), (2, "tbsp", "سكر", "sugar"), (1, "tbsp", "بيكنج باودر", "baking powder"), (2, "pc", "بيض", "eggs"), (1.75, "cup", "حليب", "milk"),
   (0.5, "cup", "زبدة مذابة", "melted butter"), (1, "tsp", "فانيليا", "vanilla")],
  [S("اخلطي المكونات الجافة، ثم أضيفي البيض والحليب والزبدة والفانيليا.", "Mix the dry ingredients, then add the eggs, milk, butter and vanilla."),
   S("سخّني جهاز الوافل وادهنيه.", "Heat and grease the waffle iron."),
   S("اسكبي الخليط واطهيه حتى يحمرّ ويقرمش.", "Pour in batter and cook until golden and crisp.", 4)])

R("french-toast", "western", "tray", "فرنش توست", "French Toast", 15, 2, 1,
  [(4, "pc", "شريحة توست سميكة", "thick bread slices"), (2, "pc", "بيض", "eggs"), (0.5, "cup", "حليب", "milk"), (1, "tsp", "قرفة", "cinnamon"), (1, "tbsp", "سكر", "sugar"),
   (1, "tbsp", "زبدة", "butter")],
  [S("اخفقي البيض والحليب والقرفة والسكر.", "Whisk the eggs, milk, cinnamon and sugar."),
   S("اغمسي الشرائح في الخليط من الجهتين.", "Dip the slices on both sides."),
   S("حمّريها في الزبدة على نار متوسطة.", "Fry in butter over medium heat until golden.", 3)], tags=["quick"])

R("donuts", "western", "donut", "دونات", "Glazed Donuts", 120, 12, 3,
  [(3.5, "cup", "دقيق", "flour"), (1, "tbsp", "خميرة", "yeast"), (0.25, "cup", "سكر", "sugar"), (1, "cup", "حليب دافئ", "warm milk"), (2, "pc", "بيض", "eggs"),
   (60, "g", "زبدة طرية", "soft butter"), (null, "pc", "زيت للقلي", "oil for frying"), (2, "cup", "سكر بودرة", "icing sugar"), (4, "tbsp", "حليب للتغطية", "milk for glaze")],
  [S("اعجني الدقيق والخميرة والسكر والحليب والبيض، ثم أضيفي الزبدة حتى تصبح العجينة ناعمة.", "Knead the flour, yeast, sugar, milk and eggs, then work in the butter until smooth.", 10),
   S("اتركيها تتخمر حتى تتضاعف.", "Leave to rise until doubled.", 60),
   S("افرديها بسمك 1.5 سم واقطعي الدونات، واتركيها تنتفخ مرة ثانية.", "Roll 1.5 cm thick, cut donuts and let them rise again.", 30),
   S("اقليها في زيت على 175 درجة دقيقة لكل جهة.", "Fry in oil at 175°C, about a minute a side.", 2),
   S("اغمسيها في خليط السكر البودرة والحليب.", "Dip in the icing sugar and milk glaze.")])

R("churros", "western", "roll", "تشوروز", "Churros with Chocolate", 35, 4, 2,
  [(1, "cup", "ماء", "water"), (2, "tbsp", "سكر", "sugar"), (2, "tbsp", "زبدة", "butter"), (1, "cup", "دقيق", "flour"), (1, "pc", "بيضة", "egg"),
   (null, "pc", "زيت للقلي", "oil for frying"), (0.5, "cup", "سكر بالقرفة", "cinnamon sugar"), (100, "g", "شوكولاتة مع كريمة للصوص", "chocolate with cream for dipping")],
  [S("اغلي الماء مع السكر والزبدة، وأضيفي الدقيق وحرّكي حتى تتكور العجينة.", "Boil the water, sugar and butter, add the flour and stir into a ball.", 2),
   S("اتركيها تبرد قليلًا ثم أضيفي البيضة.", "Cool slightly, then beat in the egg."),
   S("اعصريها بنزّالة نجمة في الزيت الساخن واقليها حتى تحمرّ.", "Pipe through a star nozzle into hot oil and fry until golden.", 3),
   S("دحرجيها في السكر بالقرفة، وقدّميها مع صوص الشوكولاتة.", "Roll in cinnamon sugar and serve with chocolate sauce.")])

R("apple-pie", "western", "pie", "فطيرة التفاح", "Apple Pie", 90, 8, 3,
  [(2, "pc", "عجينة فطيرة جاهزة أو منزلية", "pie crusts, shop-bought or homemade"), (6, "pc", "تفاح مقطع شرائح", "apples, sliced"), (0.66, "cup", "سكر", "sugar"),
   (2, "tbsp", "دقيق", "flour"), (1, "tsp", "قرفة", "cinnamon"), (1, "tbsp", "عصير ليمون", "lemon juice"), (1, "pc", "بيضة للدهن", "egg for glazing")],
  [S("اخلطي التفاح مع السكر والدقيق والقرفة والليمون.", "Toss the apples with sugar, flour, cinnamon and lemon."),
   S("بطّني قالب الفطيرة بعجينة، واملئيه بالتفاح.", "Line a pie dish with one crust and fill with the apples."),
   S("غطّيه بالعجينة الثانية واغلقي الأطراف، واعملي فتحات صغيرة وادهنيه بالبيض.", "Cover with the second crust, seal, cut vents and brush with egg."),
   S("اخبزيه على 200 درجة ثم 180 درجة حتى يحمرّ ويغلي الحشو.", "Bake at 200°C then 180°C until golden and bubbling.", 55),
   S("اتركيه يبرد ساعة قبل التقطيع.", "Cool for an hour before slicing.", 60)])

R("lemon-tart", "western", "pie", "تارت الليمون", "Lemon Tart", 75, 8, 3,
  [(1, "pc", "قاعدة تارت مخبوزة", "baked tart shell"), (4, "pc", "بيض", "eggs"), (0.75, "cup", "سكر", "sugar"), (0.5, "cup", "عصير ليمون", "lemon juice"),
   (1, "tbsp", "بشر ليمون", "lemon zest"), (150, "ml", "كريمة", "cream")],
  [S("اخفقي البيض والسكر والليمون والبشر والكريمة دون إدخال هواء.", "Whisk the eggs, sugar, lemon juice, zest and cream without adding air."),
   S("اسكبيه في قاعدة التارت.", "Pour into the tart shell."),
   S("اخبزيه على 150 درجة حتى يثبت مع اهتزاز خفيف في الوسط.", "Bake at 150°C until set with a slight wobble in the centre.", 30),
   S("بردّيه تمامًا قبل التقديم.", "Chill completely before serving.", 120)])

R("fruit-tart", "western", "pie", "تارت الفواكه بالكاسترد", "Custard Fruit Tart", 60, 8, 2,
  [(1, "pc", "قاعدة تارت مخبوزة", "baked tart shell"), (2, "cup", "كاسترد سميك بارد", "thick cold custard"), (2, "cup", "فواكه مشكلة", "mixed fruit"),
   (2, "tbsp", "مربى مشمش للتلميع", "apricot jam for glazing")],
  [S("افردي الكاسترد في قاعدة التارت.", "Spread the custard in the tart shell."),
   S("رصّي الفواكه بشكل جميل.", "Arrange the fruit neatly on top."),
   S("سخّني المربى وادهني بها الفواكه لتلمع، ثم بردّيها.", "Warm the jam, brush over the fruit to glaze and chill.", 30)])

R("cinnamon-rolls", "western", "roll", "سينابون", "Cinnamon Rolls", 150, 12, 3,
  [(4, "cup", "دقيق", "flour"), (1, "tbsp", "خميرة", "yeast"), (0.33, "cup", "سكر", "sugar"), (1, "cup", "حليب دافئ", "warm milk"), (1, "pc", "بيضة", "egg"),
   (80, "g", "زبدة طرية", "soft butter"), (0.75, "cup", "سكر بني", "brown sugar"), (2, "tbsp", "قرفة", "cinnamon"), (60, "g", "زبدة للحشوة", "butter for filling"),
   (120, "g", "جبنة كريمية", "cream cheese"), (1, "cup", "سكر بودرة", "icing sugar")],
  [S("اعجني الدقيق والخميرة والسكر والحليب والبيضة والزبدة حتى تصبح ناعمة، واتركيها تتخمر.", "Knead the flour, yeast, sugar, milk, egg and butter until smooth and let rise.", 60),
   S("افرديها مستطيلًا، وادهنيها بالزبدة ورشّي السكر البني والقرفة.", "Roll into a rectangle, spread with butter and sprinkle brown sugar and cinnamon."),
   S("لفّيها واقطعيها 12 قطعة، ورصّيها في صينية واتركيها تنتفخ.", "Roll up, cut into 12, arrange in a tin and let rise.", 30),
   S("اخبزيها على 180 درجة حتى تحمرّ.", "Bake at 180°C until golden.", 22),
   S("اخفقي الجبنة والسكر البودرة وافرديها عليها وهي دافئة.", "Beat the cream cheese and icing sugar and spread over while warm.")])

R("croissant-bread-pudding", "western", "tray", "بودنج الخبز", "Bread and Butter Pudding", 50, 6, 1,
  [(8, "pc", "شريحة خبز بالزبدة", "buttered bread slices"), (0.5, "cup", "زبيب", "raisins"), (3, "pc", "بيض", "eggs"), (2, "cup", "حليب", "milk"), (0.33, "cup", "سكر", "sugar"),
   (1, "tsp", "قرفة", "cinnamon")],
  [S("رصّي الخبز في طبق فرن مع الزبيب.", "Layer the bread in a baking dish with the raisins."),
   S("اخفقي البيض والحليب والسكر واسكبيه على الخبز، واتركيه يتشرب.", "Whisk the eggs, milk and sugar, pour over and leave to soak.", 15),
   S("رشّي القرفة واخبزيه على 175 درجة حتى ينتفخ ويحمرّ.", "Sprinkle with cinnamon and bake at 175°C until puffed and golden.", 35)])

R("creme-brulee", "western", "cup", "كريم بروليه", "Crème Brûlée", 60, 4, 3,
  [(500, "ml", "كريمة طبخ", "cream"), (5, "pc", "صفار بيض", "egg yolks"), (0.33, "cup", "سكر", "sugar"), (1, "tsp", "فانيليا", "vanilla"), (4, "tbsp", "سكر للتحميص", "sugar for the top")],
  [S("سخّني الكريمة مع الفانيليا دون غليان.", "Heat the cream with the vanilla without boiling."),
   S("اخفقي الصفار والسكر، ثم أضيفي الكريمة تدريجيًا وصفّيه.", "Whisk the yolks and sugar, add the cream gradually and strain."),
   S("وزّعيه في أكواب واخبزيه في حمام مائي على 150 درجة حتى يثبت.", "Pour into ramekins and bake in a water bath at 150°C until set.", 35),
   S("بردّيه، ثم رشّي السكر على الوجه وحمّصيه بالشعلة أو الشواية حتى يتكرمل.", "Chill, then sprinkle with sugar and caramelise with a torch or grill.")])

R("profiteroles", "western", "ball", "بروفيترول", "Profiteroles", 60, 6, 3,
  [(1, "cup", "ماء", "water"), (100, "g", "زبدة", "butter"), (1, "cup", "دقيق", "flour"), (4, "pc", "بيض", "eggs"), (2, "cup", "كريمة مخفوقة أو كاسترد", "whipped cream or custard"),
   (150, "g", "شوكولاتة مع كريمة للصوص", "chocolate with cream for the sauce")],
  [S("اغلي الماء والزبدة، وأضيفي الدقيق وحرّكي حتى تتكور العجينة.", "Boil the water and butter, add the flour and stir to a ball.", 2),
   S("اتركيها تبرد قليلًا، وأضيفي البيض واحدة واحدة حتى تلمع.", "Cool slightly, then beat in the eggs one at a time until glossy."),
   S("اعصري كرات صغيرة على صينية، واخبزيها على 200 درجة دون فتح الفرن.", "Pipe small mounds on a tray and bake at 200°C without opening the oven.", 25),
   S("بعد أن تبرد احشيها بالكريمة، واسكبي صوص الشوكولاتة.", "Once cool, fill with cream and pour over chocolate sauce.")])

R("eclairs", "western", "roll", "إكلير", "Chocolate Éclairs", 70, 12, 3,
  [(1, "cup", "عجينة الشو (كالبروفيترول)", "choux pastry (as for profiteroles)"), (2, "cup", "كاسترد فانيليا سميك", "thick vanilla custard"),
   (100, "g", "شوكولاتة", "chocolate"), (60, "ml", "كريمة", "cream")],
  [S("اعصري عجينة الشو أصابع بطول 12 سم.", "Pipe the choux into 12 cm fingers."),
   S("اخبزيها على 200 درجة حتى تنتفخ وتحمرّ.", "Bake at 200°C until puffed and golden.", 30),
   S("احشيها بالكاسترد من فتحة صغيرة.", "Fill with custard through a small hole."),
   S("ذوّبي الشوكولاتة في الكريمة الساخنة واغمسي الوجه فيها.", "Melt the chocolate into the hot cream and dip the tops.")])

R("brownie-sundae", "western", "glass", "صنداي البراونيز", "Brownie Sundae", 5, 2, 1,
  [(2, "pc", "مربع براونيز", "brownie squares"), (2, "pc", "كرة آيس كريم", "scoops ice cream"), (3, "tbsp", "صوص شوكولاتة", "chocolate sauce"), (1, "tbsp", "مكسرات", "nuts")],
  [S("سخّني البراونيز قليلًا.", "Warm the brownies slightly."),
   S("ضعي الآيس كريم فوقه واسكبي الصوص ورشّي المكسرات.", "Top with ice cream, chocolate sauce and nuts.")])

R("cheesecake-bars", "western", "tray", "أصابع التشيز كيك بالتوت", "Blueberry Cheesecake Bars", 60, 16, 2,
  [(200, "g", "بسكويت مطحون", "biscuit crumbs"), (80, "g", "زبدة", "butter"), (500, "g", "جبنة كريمية", "cream cheese"), (0.66, "cup", "سكر", "sugar"), (2, "pc", "بيض", "eggs"),
   (1, "cup", "توت أزرق", "blueberries")],
  [S("اضغطي البسكويت مع الزبدة في صينية مربعة.", "Press the crumbs and butter into a square tin."),
   S("اخفقي الجبنة والسكر والبيض بهدوء وافرديها.", "Beat the cream cheese, sugar and eggs gently and spread over."),
   S("وزّعي التوت واخبزيها على 160 درجة حتى تثبت.", "Scatter the berries and bake at 160°C until set.", 35),
   S("بردّيها جيدًا قبل التقطيع.", "Chill well before cutting.", 180)])

R("banoffee", "western", "pie", "بانوفي", "Banoffee Pie", 25, 8, 1,
  [(250, "g", "بسكويت دايجستف", "digestive biscuits"), (100, "g", "زبدة مذابة", "melted butter"), (1, "can", "دولسي دي ليتشي", "dulce de leche"), (3, "pc", "موز", "bananas"),
   (300, "ml", "كريمة خفق", "whipping cream"), (1, "tbsp", "كاكاو أو شوكولاتة مبشورة", "cocoa or grated chocolate")],
  [S("اضغطي البسكويت المطحون مع الزبدة في قالب وبردّيه.", "Press the crushed biscuits and butter into a tin and chill.", 20),
   S("افردي الدولسي دي ليتشي، ثم شرائح الموز.", "Spread the dulce de leche, then the banana slices."),
   S("غطّيها بالكريمة المخفوقة ورشّي الكاكاو.", "Cover with whipped cream and dust with cocoa.")])

R("key-lime-pie", "western", "pie", "فطيرة الليمون الأخضر", "Key Lime Pie", 45, 8, 2,
  [(200, "g", "بسكويت مطحون", "biscuit crumbs"), (80, "g", "زبدة", "butter"), (1, "can", "حليب مكثف", "condensed milk"), (4, "pc", "صفار بيض", "egg yolks"),
   (0.5, "cup", "عصير ليمون أخضر", "lime juice"), (1, "tbsp", "بشر ليمون", "lime zest")],
  [S("اضغطي البسكويت والزبدة في قالب واخبزيه على 175 درجة.", "Press the crumbs and butter into a dish and bake at 175°C.", 10),
   S("اخفقي الحليب المكثف والصفار والعصير والبشر.", "Whisk the condensed milk, yolks, juice and zest."),
   S("اسكبيه على القاعدة واخبزيه حتى يثبت.", "Pour onto the base and bake until set.", 15),
   S("بردّيه 4 ساعات.", "Chill for 4 hours.", 240)])

R("baked-apples", "western", "ball", "تفاح مشوي بالقرفة", "Cinnamon Baked Apples", 40, 4, 1,
  [(4, "pc", "تفاح", "apples"), (2, "tbsp", "عسل", "honey"), (0.25, "cup", "شوفان", "oats"), (2, "tbsp", "جوز", "walnuts"), (1, "tsp", "قرفة", "cinnamon"), (1, "tbsp", "زبدة", "butter")],
  [S("انزعي قلب التفاح من الأعلى دون ثقب القاع.", "Core the apples from the top without piercing the bottom."),
   S("اخلطي الشوفان والجوز والقرفة والعسل والزبدة واحشي التفاح.", "Mix the oats, walnuts, cinnamon, honey and butter and stuff the apples."),
   S("اخبزيها على 180 درجة حتى تلين.", "Bake at 180°C until tender.", 35)], tags=["healthy"])

R("chocolate-fondue", "western", "cup", "فوندو الشوكولاتة", "Chocolate Fondue", 10, 4, 1,
  [(200, "g", "شوكولاتة", "chocolate"), (150, "ml", "كريمة", "cream"), (3, "cup", "فواكه ومارشملو للغمس", "fruit and marshmallows for dipping")],
  [S("سخّني الكريمة حتى تبدأ بالغليان، واسكبيها على الشوكولاتة.", "Heat the cream until just simmering and pour over the chocolate."),
   S("اتركيها دقيقة ثم حرّكي حتى تنعم.", "Leave a minute, then stir until smooth.", 1),
   S("قدّميها دافئة مع الفواكه.", "Serve warm with the fruit.")], tags=["quick"])

R("crumble-berry", "western", "pie", "كرامبل التوت", "Berry Crumble", 45, 6, 1,
  [(4, "cup", "توت مشكل", "mixed berries"), (2, "tbsp", "سكر", "sugar"), (1, "cup", "دقيق", "flour"), (0.5, "cup", "شوفان", "oats"), (0.5, "cup", "سكر بني", "brown sugar"),
   (100, "g", "زبدة باردة", "cold butter")],
  [S("ضعي التوت مع السكر في طبق فرن.", "Put the berries and sugar in a baking dish."),
   S("افركي الدقيق والشوفان والسكر البني مع الزبدة حتى يصبح فتاتًا.", "Rub the flour, oats, brown sugar and butter into crumbs."),
   S("وزّعيه على التوت واخبزيه على 190 درجة حتى يحمرّ.", "Scatter over the berries and bake at 190°C until golden.", 35)])

R("smores-bars", "western", "tray", "أصابع السمورز", "S'mores Bars", 35, 12, 1,
  [(1.5, "cup", "بسكويت مطحون", "biscuit crumbs"), (80, "g", "زبدة", "butter"), (200, "g", "شوكولاتة", "chocolate"), (3, "cup", "مارشملو صغير", "mini marshmallows")],
  [S("اضغطي البسكويت والزبدة في صينية واخبزيه على 175 درجة.", "Press the crumbs and butter into a tin and bake at 175°C.", 10),
   S("وزّعي الشوكولاتة المقطعة ثم المارشملو.", "Scatter chopped chocolate, then the marshmallows."),
   S("أعيديه تحت الشواية حتى يحمرّ المارشملو، وراقبيه.", "Grill until the marshmallows brown, watching closely.", 2)])

R("rice-krispies", "western", "tray", "مربعات رايس كريسبي", "Rice Krispie Treats", 15, 12, 1,
  [(50, "g", "زبدة", "butter"), (300, "g", "مارشملو", "marshmallows"), (6, "cup", "رقائق أرز", "puffed rice cereal")],
  [S("ذوّبي الزبدة والمارشملو على نار هادئة.", "Melt the butter and marshmallows over low heat.", 4),
   S("أضيفي رقائق الأرز وقلّبي بسرعة.", "Stir in the cereal quickly."),
   S("اضغطيها في صينية مدهونة واتركيها تبرد ثم قطّعيها.", "Press into a greased tin, cool and cut.", 30)], tags=["quick"])

R("hot-chocolate", "western", "cup", "شوكولاتة ساخنة كثيفة", "Thick Hot Chocolate", 10, 2, 1,
  [(2, "cup", "حليب", "milk"), (100, "g", "شوكولاتة داكنة", "dark chocolate"), (1, "tbsp", "سكر", "sugar"), (1, "tsp", "نشا", "cornstarch")],
  [S("ذوّبي النشا في قليل من الحليب البارد.", "Dissolve the starch in a little cold milk."),
   S("سخّني باقي الحليب مع السكر، وأضيفي الشوكولاتة والنشا وحرّكي حتى يثقل.", "Heat the rest of the milk with sugar, add the chocolate and starch and stir until thick.", 5)], tags=["quick"])

R("scones", "western", "cookie", "سكونز", "Scones with Jam and Cream", 35, 8, 1,
  [(2, "cup", "دقيق", "flour"), (1, "tbsp", "بيكنج باودر", "baking powder"), (2, "tbsp", "سكر", "sugar"), (80, "g", "زبدة باردة", "cold butter"), (0.75, "cup", "حليب", "milk"),
   (0.5, "cup", "مربى", "jam"), (0.5, "cup", "قشطة", "clotted cream")],
  [S("افركي الدقيق والبيكنج باودر والسكر مع الزبدة.", "Rub the flour, baking powder and sugar with the butter."),
   S("أضيفي الحليب واجمعي العجينة بخفة دون عجن.", "Add the milk and bring together lightly without kneading."),
   S("افرديها بسمك 2.5 سم واقطعيها دوائر، واخبزيها على 220 درجة.", "Pat to 2.5 cm, cut rounds and bake at 220°C.", 12),
   S("قدّميها دافئة مع المربى والقشطة.", "Serve warm with jam and cream.")])

R("muffins-blueberry", "western", "cake", "مافن التوت الأزرق", "Blueberry Muffins", 35, 12, 1,
  [(2, "cup", "دقيق", "flour"), (0.75, "cup", "سكر", "sugar"), (2, "tsp", "بيكنج باودر", "baking powder"), (1, "pc", "بيضة", "egg"), (1, "cup", "حليب", "milk"),
   (0.33, "cup", "زيت", "oil"), (1.5, "cup", "توت أزرق", "blueberries")],
  [S("اخلطي الجاف في وعاء، والسائل في آخر.", "Mix the dry and wet ingredients separately."),
   S("اجمعيهما بخفة ثم أضيفي التوت.", "Combine lightly, then fold in the berries."),
   S("املئي الأكواب واخبزيها على 190 درجة.", "Fill the cases and bake at 190°C.", 22)])

R("muffins-chocolate", "western", "cake", "مافن الشوكولاتة", "Double Chocolate Muffins", 35, 12, 1,
  [(1.75, "cup", "دقيق", "flour"), (0.5, "cup", "كاكاو", "cocoa"), (0.75, "cup", "سكر", "sugar"), (2, "tsp", "بيكنج باودر", "baking powder"), (2, "pc", "بيض", "eggs"),
   (1, "cup", "حليب", "milk"), (0.5, "cup", "زيت", "oil"), (1, "cup", "قطع شوكولاتة", "chocolate chips")],
  [S("اخلطي الجاف، ثم أضيفي البيض والحليب والزيت.", "Mix the dry ingredients, then add the eggs, milk and oil."),
   S("أضيفي قطع الشوكولاتة.", "Fold in the chocolate chips."),
   S("اخبزيها في أكواب على 190 درجة.", "Bake in cases at 190°C.", 22)])

R("caramel-sauce", "western", "cup", "صوص الكراميل المملح", "Salted Caramel Sauce", 15, 8, 2,
  [(1, "cup", "سكر", "sugar"), (90, "g", "زبدة", "butter"), (0.5, "cup", "كريمة دافئة", "warm cream"), (1, "tsp", "ملح بحري", "sea salt")],
  [S("ذوّبي السكر في قدر على نار متوسطة حتى يصبح كهرمانيًا.", "Melt the sugar over medium heat until amber.", 7),
   S("أضيفي الزبدة وحرّكي بحذر لأنه يفور.", "Add the butter carefully; it will bubble up."),
   S("أضيفي الكريمة الدافئة تدريجيًا ثم الملح، واغليه دقيقة.", "Pour in the warm cream gradually, then the salt, and boil one minute.", 1)], tip=("لا تحركي السكر وهو يذوب؛ حرّكي القدر فقط.", "Don't stir the sugar while it melts; just swirl the pan."))

R("cobbler-peach", "western", "pie", "كوبلر الخوخ", "Peach Cobbler", 55, 6, 1,
  [(4, "cup", "خوخ مقطع", "sliced peaches"), (0.5, "cup", "سكر", "sugar"), (1, "cup", "دقيق", "flour"), (1, "cup", "حليب", "milk"), (2, "tsp", "بيكنج باودر", "baking powder"),
   (80, "g", "زبدة مذابة", "melted butter"), (1, "tsp", "قرفة", "cinnamon")],
  [S("اسكبي الزبدة في طبق فرن.", "Pour the butter into a baking dish."),
   S("اخلطي الدقيق والحليب والبيكنج باودر ونصف السكر واسكبيه فوق الزبدة دون تقليب.", "Mix flour, milk, baking powder and half the sugar and pour over the butter without stirring."),
   S("وزّعي الخوخ المخلوط بباقي السكر والقرفة.", "Spoon over the peaches tossed with the rest of the sugar and cinnamon."),
   S("اخبزيه على 180 درجة حتى يحمرّ.", "Bake at 180°C until golden.", 45)])

R("mille-feuille", "western", "tray", "ميل فوي", "Mille-Feuille", 60, 8, 3,
  [(500, "g", "عجينة باف باستري", "puff pastry"), (3, "cup", "كاسترد سميك", "thick custard"), (1, "cup", "سكر بودرة", "icing sugar"), (2, "tbsp", "ماء", "water"),
   (30, "g", "شوكولاتة مذابة", "melted chocolate")],
  [S("افردي العجينة وقطّعيها ثلاث شرائح، واخزيها بالشوكة.", "Roll the pastry into three strips and prick all over."),
   S("اخبزيها بين صينيتين على 200 درجة حتى تحمرّ وتبقى مسطحة.", "Bake pressed between two trays at 200°C until golden and flat.", 20),
   S("رصّي طبقات العجين والكاسترد.", "Stack pastry and custard in layers."),
   S("غطّي الوجه بالسكر والماء، وارسمي خطوط الشوكولاتة وبردّيه.", "Ice the top with icing sugar and water, pipe chocolate lines and chill.", 60)])

R("chocolate-truffles", "western", "ball", "ترافل الشوكولاتة", "Chocolate Truffles", 30, 20, 1,
  [(200, "g", "شوكولاتة داكنة", "dark chocolate"), (120, "ml", "كريمة", "cream"), (1, "tbsp", "زبدة", "butter"), (3, "tbsp", "كاكاو للتغطية", "cocoa for coating")],
  [S("سخّني الكريمة واسكبيها على الشوكولاتة والزبدة، وحرّكي حتى تنعم.", "Heat the cream, pour over the chocolate and butter, and stir until smooth."),
   S("بردّيها حتى تتماسك.", "Chill until firm.", 120),
   S("شكّليها كرات ودحرجيها في الكاكاو.", "Roll into balls and coat in cocoa.")])

R("energy-balls", "western", "ball", "كرات الطاقة بالشوفان", "Oat Energy Balls", 10, 16, 1,
  [(1, "cup", "شوفان", "oats"), (0.5, "cup", "زبدة فول سوداني", "peanut butter"), (0.33, "cup", "عسل", "honey"), (0.5, "cup", "شوكولاتة صغيرة", "mini chocolate chips"),
   (2, "tbsp", "بذور كتان", "flaxseed")],
  [S("اخلطي كل المكونات جيدًا.", "Mix everything well."),
   S("بردّيها قليلًا ثم شكّليها كرات.", "Chill briefly, then roll into balls.", 20)], tags=["healthy"])

R("protein-brownie", "western", "tray", "براونيز البطاطا الحلوة الصحي", "Healthy Sweet Potato Brownies", 40, 12, 1,
  [(1.5, "cup", "بطاطا حلوة مهروسة", "mashed sweet potato"), (0.5, "cup", "زبدة لوز", "almond butter"), (0.33, "cup", "عسل", "honey"), (0.33, "cup", "كاكاو", "cocoa"),
   (2, "pc", "بيض", "eggs"), (0.5, "tsp", "بيكنج صودا", "baking soda")],
  [S("اخلطي كل المكونات حتى ينعم.", "Mix everything until smooth."),
   S("اسكبيه في قالب مبطن واخبزيه على 175 درجة.", "Pour into a lined tin and bake at 175°C.", 25),
   S("اتركيه يبرد تمامًا قبل التقطيع.", "Cool completely before cutting.")], tags=["healthy"])

R("baked-oats", "western", "cup", "شوفان مخبوز بالتوت", "Berry Baked Oats", 30, 2, 1,
  [(1, "cup", "شوفان", "oats"), (1, "pc", "موزة", "banana"), (1, "pc", "بيضة", "egg"), (0.75, "cup", "حليب", "milk"), (1, "tsp", "بيكنج باودر", "baking powder"),
   (0.5, "cup", "توت", "berries")],
  [S("اخلطي الشوفان والموز والبيضة والحليب والبيكنج باودر في الخلاط.", "Blend the oats, banana, egg, milk and baking powder."),
   S("اسكبيه في طبقين صغيرين ووزّعي التوت.", "Pour into two small dishes and add the berries."),
   S("اخبزيه على 180 درجة.", "Bake at 180°C.", 22)], tags=["healthy"])

R("dutch-baby", "western", "pie", "فطيرة داتش بيبي", "Dutch Baby Pancake", 25, 2, 2,
  [(3, "pc", "بيض", "eggs"), (0.5, "cup", "دقيق", "flour"), (0.5, "cup", "حليب", "milk"), (1, "tbsp", "سكر", "sugar"), (2, "tbsp", "زبدة", "butter"),
   (1, "tbsp", "سكر بودرة وليمون للتقديم", "icing sugar and lemon to serve")],
  [S("ضعي مقلاة حديد بالزبدة في الفرن على 220 درجة حتى تسخن.", "Heat a cast-iron pan with the butter in a 220°C oven.", 8),
   S("اخلطي البيض والدقيق والحليب والسكر في الخلاط.", "Blend the eggs, flour, milk and sugar."),
   S("اسكبيه في المقلاة الساخنة واخبزيه حتى ينتفخ ويحمرّ.", "Pour into the hot pan and bake until puffed and golden.", 15),
   S("رشّي السكر البودرة والليمون وقدّميه فورًا.", "Dust with icing sugar, squeeze over lemon and serve at once.")])

R("chocolate-souffle", "western", "cup", "سوفليه الشوكولاتة", "Chocolate Soufflé", 35, 4, 3,
  [(120, "g", "شوكولاتة داكنة", "dark chocolate"), (3, "pc", "بيض مفصول", "eggs, separated"), (0.25, "cup", "سكر", "sugar"), (1, "tbsp", "زبدة للقوالب", "butter for the ramekins")],
  [S("ادهني القوالب بالزبدة ورشّيها بالسكر.", "Butter the ramekins and coat with sugar."),
   S("ذوّبي الشوكولاتة وأضيفي الصفار.", "Melt the chocolate and stir in the yolks."),
   S("اخفقي البياض مع السكر حتى قمم ثابتة، وقلّبيه بلطف.", "Whisk the whites with sugar to stiff peaks and fold in gently."),
   S("املئي القوالب واخبزيها على 190 درجة، وقدّميها فورًا.", "Fill the ramekins, bake at 190°C and serve immediately.", 14)])
