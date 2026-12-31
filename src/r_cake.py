from lib import R, S, null

def sponge(extra_ar="", extra_en=""):
    pass

R("vanilla-sponge", "cake", "cake", "كيكة الفانيليا الإسفنجية", "Vanilla Sponge Cake", 50, 10, 1,
  [(4, "pc", "بيض بحرارة الغرفة", "eggs, room temperature"), (1, "cup", "سكر", "sugar"), (1, "cup", "دقيق", "flour"), (1.5, "tsp", "بيكنج باودر", "baking powder"),
   (0.5, "cup", "حليب", "milk"), (0.33, "cup", "زيت", "oil"), (1, "tbsp", "فانيليا", "vanilla")],
  [S("سخّني الفرن على 175 درجة، وادهني قالبًا قطره 22 سم وبطّنيه بالورق.", "Preheat the oven to 175°C; grease and line a 22 cm tin."),
   S("اخفقي البيض مع السكر بسرعة عالية حتى يصبح فاتحًا ويتضاعف حجمه.", "Whisk the eggs and sugar on high until pale and doubled.", 6),
   S("أضيفي الحليب والزيت والفانيليا مع الخفق البطيء.", "Add the milk, oil and vanilla on low speed."),
   S("انخلي الدقيق والبيكنج باودر وقلّبيه بالسباتولا بلطف.", "Sift in the flour and baking powder and fold gently with a spatula."),
   S("اخبزيها حتى يخرج العود نظيفًا، ولا تفتحي الفرن في أول 20 دقيقة.", "Bake until a skewer comes out clean; don't open the oven for the first 20 minutes.", 35)],
  tip=("كل المكونات بحرارة الغرفة تعطي كيكة أعلى وأخف.", "Room-temperature ingredients give a taller, lighter cake."))

R("chocolate-cake", "cake", "cake", "كيكة الشوكولاتة الرطبة", "Moist Chocolate Cake", 55, 12, 1,
  [(1.75, "cup", "دقيق", "flour"), (2, "cup", "سكر", "sugar"), (0.75, "cup", "كاكاو", "cocoa powder"), (1.5, "tsp", "بيكنج صودا", "baking soda"),
   (1.5, "tsp", "بيكنج باودر", "baking powder"), (2, "pc", "بيض", "eggs"), (1, "cup", "حليب", "milk"), (0.5, "cup", "زيت", "oil"),
   (1, "cup", "ماء مغلي أو قهوة ساخنة", "boiling water or hot coffee"), (1, "tsp", "ملح", "salt")],
  [S("سخّني الفرن على 175 درجة وجهّزي قالبين 22 سم.", "Preheat the oven to 175°C and prepare two 22 cm tins."),
   S("اخلطي المكونات الجافة في وعاء كبير.", "Mix the dry ingredients in a large bowl."),
   S("أضيفي البيض والحليب والزيت واخفقي دقيقتين.", "Add the eggs, milk and oil and beat for two minutes.", 2),
   S("أضيفي الماء المغلي؛ سيصبح الخليط سائلًا وهذا طبيعي.", "Stir in the boiling water; the batter will be thin, which is normal."),
   S("اسكبيه في القالبين واخبزيه حتى يخرج العود نظيفًا.", "Pour into the tins and bake until a skewer comes out clean.", 32)])

R("carrot-cake", "cake", "cake", "كيكة الجزر بكريمة الجبن", "Carrot Cake with Cream Cheese Frosting", 70, 12, 2,
  [(2, "cup", "دقيق", "flour"), (1.5, "cup", "سكر بني", "brown sugar"), (2, "tsp", "قرفة", "cinnamon"), (1, "tsp", "بيكنج صودا", "baking soda"),
   (1, "tsp", "بيكنج باودر", "baking powder"), (4, "pc", "بيض", "eggs"), (1, "cup", "زيت", "oil"), (3, "cup", "جزر مبشور", "grated carrot"),
   (1, "cup", "جوز مجروش", "chopped walnuts"), (250, "g", "جبنة كريمية", "cream cheese"), (100, "g", "زبدة طرية", "soft butter"), (2, "cup", "سكر بودرة", "icing sugar")],
  [S("سخّني الفرن على 175 درجة. اخفقي البيض مع السكر البني والزيت.", "Preheat the oven to 175°C. Whisk the eggs with the brown sugar and oil."),
   S("أضيفي الدقيق والقرفة والبيكنج صودا والبيكنج باودر، ثم الجزر والجوز.", "Add the flour, cinnamon, soda and baking powder, then the carrot and walnuts."),
   S("اخبزيها في قالب مدهون حتى يخرج العود نظيفًا، ثم اتركيها تبرد تمامًا.", "Bake in a greased tin until a skewer comes out clean, then cool completely.", 45),
   S("اخفقي الجبنة مع الزبدة والسكر البودرة حتى تصبح ناعمة، وغطّي بها الكيكة.", "Beat the cream cheese, butter and icing sugar until smooth and spread over the cake.")])

R("lemon-drizzle", "cake", "cake", "كيكة الليمون بالسكر", "Lemon Drizzle Cake", 55, 10, 1,
  [(225, "g", "زبدة طرية", "soft butter"), (225, "g", "سكر", "sugar"), (4, "pc", "بيض", "eggs"), (225, "g", "دقيق ذاتي التخمير", "self-raising flour"),
   (2, "pc", "ليمون (البشر والعصير)", "lemons (zest and juice)"), (100, "g", "سكر للتغطية", "sugar for the drizzle")],
  [S("سخّني الفرن على 180 درجة. اخفقي الزبدة والسكر حتى يصبح كريميًا.", "Preheat the oven to 180°C. Beat the butter and sugar until creamy.", 4),
   S("أضيفي البيض واحدة واحدة، ثم الدقيق وبشر الليمون.", "Beat in the eggs one at a time, then the flour and lemon zest."),
   S("اخبزيها في قالب مستطيل حتى تنضج.", "Bake in a loaf tin until done.", 45),
   S("اخلطي عصير الليمون مع السكر، واسكبيه على الكيكة وهي ساخنة بعد وخزها بالشوكة.", "Mix the lemon juice with the sugar and pour over the hot cake after pricking it with a fork.")])

R("marble-cake", "cake", "cake", "كيكة الرخامية", "Marble Cake", 60, 10, 1,
  [(250, "g", "زبدة طرية", "soft butter"), (1, "cup", "سكر", "sugar"), (4, "pc", "بيض", "eggs"), (2, "cup", "دقيق", "flour"), (2, "tsp", "بيكنج باودر", "baking powder"),
   (0.5, "cup", "حليب", "milk"), (3, "tbsp", "كاكاو", "cocoa"), (2, "tbsp", "حليب إضافي", "extra milk")],
  [S("سخّني الفرن على 175 درجة. اخفقي الزبدة والسكر، ثم البيض.", "Preheat the oven to 175°C. Cream the butter and sugar, then beat in the eggs."),
   S("أضيفي الدقيق والبيكنج باودر بالتبادل مع الحليب.", "Add the flour and baking powder, alternating with the milk."),
   S("قسّمي الخليط نصفين، وأضيفي الكاكاو والحليب الإضافي لأحدهما.", "Split the batter in two and add the cocoa and extra milk to one half."),
   S("ضعي ملاعق من الخليطين بالتبادل في القالب، وارسمي خطوطًا بسكين.", "Spoon both batters alternately into the tin and swirl with a knife."),
   S("اخبزيها حتى يخرج العود نظيفًا.", "Bake until a skewer comes out clean.", 50)])

R("banana-bread", "cake", "cake", "خبز الموز", "Banana Bread", 70, 10, 1,
  [(3, "pc", "موز ناضج جدًا", "very ripe bananas"), (0.33, "cup", "زبدة مذابة", "melted butter"), (0.66, "cup", "سكر بني", "brown sugar"), (1, "pc", "بيضة", "egg"),
   (1, "tsp", "فانيليا", "vanilla"), (1, "tsp", "بيكنج صودا", "baking soda"), (1.5, "cup", "دقيق", "flour"), (1, "pinch", "ملح", "salt")],
  [S("سخّني الفرن على 175 درجة. اهرسي الموز جيدًا.", "Preheat the oven to 175°C. Mash the bananas well."),
   S("أضيفي الزبدة والسكر والبيضة والفانيليا.", "Stir in the butter, sugar, egg and vanilla."),
   S("أضيفي الدقيق والصودا والملح وقلّبي حتى يختفي الدقيق فقط.", "Fold in the flour, soda and salt just until no flour shows."),
   S("اخبزيه في قالب مستطيل حتى يخرج العود نظيفًا.", "Bake in a loaf tin until a skewer comes out clean.", 55)])

R("red-velvet", "cake", "cake", "كيكة الريد فيلفت", "Red Velvet Cake", 60, 12, 2,
  [(2.5, "cup", "دقيق", "flour"), (1.5, "cup", "سكر", "sugar"), (1, "tbsp", "كاكاو", "cocoa"), (1, "tsp", "بيكنج صودا", "baking soda"), (2, "pc", "بيض", "eggs"),
   (1.5, "cup", "زيت", "oil"), (1, "cup", "لبن رائب", "buttermilk"), (1, "tbsp", "صبغة حمراء", "red food colouring"), (1, "tsp", "خل", "vinegar"),
   (400, "g", "جبنة كريمية", "cream cheese"), (1.5, "cup", "سكر بودرة", "icing sugar"), (200, "ml", "كريمة خفق", "whipping cream")],
  [S("سخّني الفرن على 175 درجة. اخلطي الدقيق والسكر والكاكاو والصودا.", "Preheat the oven to 175°C. Mix the flour, sugar, cocoa and soda."),
   S("اخفقي البيض والزيت واللبن والصبغة والخل، ثم أضيفيها للجاف.", "Whisk the eggs, oil, buttermilk, colouring and vinegar, then add to the dry mix."),
   S("اخبزيها في قالبين حتى تنضج واتركيها تبرد.", "Bake in two tins until done and let cool.", 30),
   S("اخفقي الجبنة والسكر، ثم أضيفي الكريمة المخفوقة، وغطّي الطبقات.", "Beat the cream cheese and sugar, fold in the whipped cream, and frost the layers.")])

R("mug-cake", "cake", "cup", "كيكة الكوب بالمايكرويف", "Microwave Mug Cake", 5, 1, 1,
  [(4, "tbsp", "دقيق", "flour"), (3, "tbsp", "سكر", "sugar"), (2, "tbsp", "كاكاو", "cocoa"), (0.25, "tsp", "بيكنج باودر", "baking powder"),
   (3, "tbsp", "حليب", "milk"), (2, "tbsp", "زيت", "oil"), (1, "tbsp", "قطع شوكولاتة", "chocolate chips")],
  [S("اخلطي المكونات الجافة في كوب كبير يصلح للمايكرويف.", "Mix the dry ingredients in a large microwave-safe mug."),
   S("أضيفي الحليب والزيت وقلّبي جيدًا، ثم ضعي الشوكولاتة.", "Stir in the milk and oil, then drop in the chocolate."),
   S("اطهيها في المايكرويف بقوة عالية حتى تنتفخ.", "Microwave on high until risen.", 1.5)])

R("orange-cake", "cake", "cake", "كيكة البرتقال", "Orange Cake", 50, 10, 1,
  [(3, "pc", "بيض", "eggs"), (1, "cup", "سكر", "sugar"), (0.75, "cup", "زيت", "oil"), (1, "cup", "عصير برتقال", "orange juice"), (1, "tbsp", "بشر برتقال", "orange zest"),
   (2, "cup", "دقيق", "flour"), (1, "tbsp", "بيكنج باودر", "baking powder")],
  [S("سخّني الفرن على 180 درجة. اخفقي البيض والسكر حتى يبيض.", "Preheat the oven to 180°C. Whisk the eggs and sugar until pale.", 4),
   S("أضيفي الزيت والعصير والبشر.", "Add the oil, juice and zest."),
   S("أضيفي الدقيق والبيكنج باودر وقلّبي بلطف.", "Fold in the flour and baking powder."),
   S("اخبزيها في قالب مدهون حتى تنضج.", "Bake in a greased tin until done.", 35)])

R("cheesecake-baked", "cake", "cake", "تشيز كيك مخبوز", "Baked New York Cheesecake", 90, 12, 3,
  [(200, "g", "بسكويت دايجستف", "digestive biscuits"), (80, "g", "زبدة مذابة", "melted butter"), (750, "g", "جبنة كريمية", "cream cheese"), (1, "cup", "سكر", "sugar"),
   (3, "pc", "بيض", "eggs"), (200, "ml", "قشطة حامضة أو كريمة", "sour cream or cream"), (2, "tbsp", "دقيق", "flour"), (1, "tsp", "فانيليا", "vanilla")],
  [S("اخلطي البسكويت المطحون بالزبدة واضغطيه في قالب بقاع متحرك، واخبزيه على 160 درجة.", "Mix the crushed biscuits with butter, press into a springform tin and bake at 160°C.", 10),
   S("اخفقي الجبنة والسكر على سرعة منخفضة حتى ينعم، ثم البيض واحدة واحدة.", "Beat the cream cheese and sugar on low until smooth, then the eggs one by one."),
   S("أضيفي القشطة والدقيق والفانيليا دون إفراط في الخفق.", "Add the sour cream, flour and vanilla without overbeating."),
   S("اسكبيه على القاعدة واخبزيه على 150 درجة حتى تثبت الأطراف ويبقى الوسط مهتزًا قليلًا.", "Pour over the base and bake at 150°C until the edges set but the centre still wobbles.", 60),
   S("أطفئي الفرن واتركيه داخله مع فتح الباب قليلًا، ثم بردّيه ليلة كاملة.", "Turn the oven off and leave it inside with the door ajar, then chill overnight.", 60)],
  tip=("الخفق البطيء يمنع دخول الهواء وتشقق الوجه.", "Beating slowly keeps air out and stops the top cracking."))

R("tres-leches", "cake", "cake", "كيكة الثلاث حليب", "Tres Leches Cake", 60, 12, 2,
  [(5, "pc", "بيض", "eggs"), (1, "cup", "سكر", "sugar"), (1, "cup", "دقيق", "flour"), (1.5, "tsp", "بيكنج باودر", "baking powder"), (0.33, "cup", "حليب", "milk"),
   (1, "can", "حليب مكثف محلى", "sweetened condensed milk"), (1, "can", "حليب مبخر", "evaporated milk"), (1, "cup", "كريمة طبخ", "cooking cream"),
   (1, "cup", "كريمة مخفوقة", "whipped cream"), (1, "tsp", "قرفة", "cinnamon")],
  [S("اعملي كيكة إسفنجية من البيض والسكر والدقيق والبيكنج باودر والحليب، واخبزيها في صينية على 175 درجة.", "Make a sponge from the eggs, sugar, flour, baking powder and milk and bake in a tray at 175°C.", 30),
   S("اخلطي أنواع الحليب الثلاثة.", "Mix the three milks."),
   S("اخزي الكيكة الدافئة بالشوكة واسكبي الحليب عليها تدريجيًا.", "Prick the warm cake all over and pour the milk on slowly."),
   S("بردّيها عدة ساعات، ثم غطّيها بالكريمة ورشّي القرفة.", "Chill for a few hours, then top with whipped cream and cinnamon.", 180)])

R("date-cake", "cake", "cake", "كيكة التمر", "Date Cake", 60, 10, 1,
  [(1.5, "cup", "تمر منزوع النوى", "pitted dates"), (1, "cup", "ماء مغلي", "boiling water"), (1, "tsp", "بيكنج صودا", "baking soda"), (100, "g", "زبدة", "butter"),
   (0.5, "cup", "سكر بني", "brown sugar"), (2, "pc", "بيض", "eggs"), (1.5, "cup", "دقيق", "flour"), (1, "tsp", "بيكنج باودر", "baking powder"), (1, "tsp", "قرفة", "cinnamon")],
  [S("انقعي التمر في الماء المغلي مع الصودا، ثم اهرسيه.", "Soak the dates in the boiling water with the soda, then mash.", 15),
   S("اخفقي الزبدة والسكر والبيض، وأضيفي التمر.", "Cream the butter, sugar and eggs, then add the dates."),
   S("أضيفي الدقيق والبيكنج باودر والقرفة.", "Fold in the flour, baking powder and cinnamon."),
   S("اخبزيها على 175 درجة حتى تنضج، وقدّميها مع صوص الكراميل.", "Bake at 175°C until done and serve with caramel sauce.", 40)])

R("sticky-toffee", "cake", "cake", "بودينغ التوفي", "Sticky Toffee Pudding", 55, 8, 2,
  [(200, "g", "تمر", "dates"), (250, "ml", "ماء مغلي", "boiling water"), (1, "tsp", "بيكنج صودا", "baking soda"), (80, "g", "زبدة", "butter"), (150, "g", "سكر بني", "brown sugar"),
   (2, "pc", "بيض", "eggs"), (175, "g", "دقيق ذاتي التخمير", "self-raising flour"), (150, "ml", "كريمة", "cream"), (100, "g", "سكر بني للصوص", "brown sugar for sauce"),
   (60, "g", "زبدة للصوص", "butter for sauce")],
  [S("انقعي التمر في الماء المغلي مع الصودا واهرسيه.", "Soak the dates in boiling water with the soda and mash.", 10),
   S("اخفقي الزبدة والسكر، ثم البيض، ثم الدقيق والتمر.", "Cream the butter and sugar, beat in the eggs, then the flour and dates."),
   S("اخبزيها على 180 درجة في قالب مربع.", "Bake at 180°C in a square tin.", 30),
   S("للصوص: اغلي الكريمة مع السكر والزبدة حتى يثقل، واسكبيه على الكيكة الساخنة.", "For the sauce, boil the cream, sugar and butter until thick and pour over the hot cake.", 5)])

R("honey-cake", "cake", "cake", "كيكة العسل", "Honey Cake", 50, 12, 1,
  [(3, "pc", "بيض", "eggs"), (0.5, "cup", "سكر", "sugar"), (0.5, "cup", "عسل", "honey"), (0.5, "cup", "زيت", "oil"), (0.5, "cup", "زبادي", "yogurt"),
   (2, "cup", "دقيق", "flour"), (2, "tsp", "بيكنج باودر", "baking powder"), (0.5, "cup", "عسل للتغطية", "honey for topping")],
  [S("سخّني الفرن على 175 درجة. اخفقي البيض والسكر والعسل.", "Preheat the oven to 175°C. Whisk the eggs, sugar and honey."),
   S("أضيفي الزيت والزبادي، ثم الدقيق والبيكنج باودر.", "Add the oil and yogurt, then the flour and baking powder."),
   S("اخبزيها في صينية حتى تنضج.", "Bake in a tray until done.", 30),
   S("اخزيها بالشوكة واسكبي العسل الدافئ عليها.", "Prick all over and pour warm honey on top.")])

R("pound-cake", "cake", "cake", "كيكة الزبدة", "Butter Pound Cake", 75, 10, 1,
  [(250, "g", "زبدة طرية", "soft butter"), (250, "g", "سكر", "sugar"), (4, "pc", "بيض", "eggs"), (250, "g", "دقيق", "flour"), (1, "tsp", "بيكنج باودر", "baking powder"),
   (1, "tsp", "فانيليا", "vanilla"), (1, "pinch", "ملح", "salt")],
  [S("سخّني الفرن على 165 درجة. اخفقي الزبدة والسكر حتى يصبح فاتحًا جدًا.", "Preheat the oven to 165°C. Beat the butter and sugar until very pale.", 6),
   S("أضيفي البيض واحدة واحدة مع الخفق، ثم الفانيليا.", "Beat in the eggs one at a time, then the vanilla."),
   S("قلّبي الدقيق والبيكنج باودر والملح.", "Fold in the flour, baking powder and salt."),
   S("اخبزيها في قالب مستطيل حتى يخرج العود نظيفًا.", "Bake in a loaf tin until a skewer comes out clean.", 60)])

R("coffee-cake", "cake", "cake", "كيكة القهوة بالجوز", "Coffee Walnut Cake", 50, 10, 2,
  [(200, "g", "زبدة", "butter"), (200, "g", "سكر بني", "brown sugar"), (4, "pc", "بيض", "eggs"), (200, "g", "دقيق ذاتي التخمير", "self-raising flour"),
   (2, "tbsp", "قهوة سريعة الذوبان مذابة", "instant coffee, dissolved"), (100, "g", "جوز مجروش", "chopped walnuts"), (150, "g", "زبدة للكريمة", "butter for frosting"),
   (300, "g", "سكر بودرة", "icing sugar")],
  [S("اخفقي الزبدة والسكر، ثم البيض، ثم الدقيق ونصف القهوة والجوز.", "Cream butter and sugar, beat in the eggs, then fold in the flour, half the coffee and the walnuts."),
   S("اخبزيها في قالبين على 180 درجة.", "Bake in two tins at 180°C.", 25),
   S("اخفقي زبدة الكريمة والسكر البودرة وباقي القهوة، وافرديها بين الطبقتين وعلى الوجه.", "Beat the frosting butter, icing sugar and remaining coffee and spread between and over the layers.")])

R("apple-cake", "cake", "cake", "كيكة التفاح بالقرفة", "Cinnamon Apple Cake", 60, 10, 1,
  [(3, "pc", "تفاح مقطع", "apples, sliced"), (1, "tsp", "قرفة", "cinnamon"), (3, "pc", "بيض", "eggs"), (0.75, "cup", "سكر", "sugar"), (0.5, "cup", "زيت", "oil"),
   (0.5, "cup", "حليب", "milk"), (1.5, "cup", "دقيق", "flour"), (2, "tsp", "بيكنج باودر", "baking powder")],
  [S("اخلطي التفاح مع القرفة وملعقة سكر.", "Toss the apples with the cinnamon and a spoon of sugar."),
   S("اخفقي البيض والسكر والزيت والحليب، ثم أضيفي الدقيق والبيكنج باودر.", "Whisk the eggs, sugar, oil and milk, then add the flour and baking powder."),
   S("اسكبي الخليط في القالب ورصّي التفاح على الوجه.", "Pour into the tin and arrange the apples on top."),
   S("اخبزيها على 175 درجة حتى تنضج.", "Bake at 175°C until done.", 45)])

R("black-forest", "cake", "cake", "كيكة الغابة السوداء", "Black Forest Cake", 90, 12, 3,
  [(1, "pc", "كيكة شوكولاتة بطبقتين", "two-layer chocolate cake"), (500, "ml", "كريمة خفق", "whipping cream"), (3, "tbsp", "سكر بودرة", "icing sugar"),
   (400, "g", "كرز منزوع النوى", "pitted cherries"), (0.5, "cup", "شراب الكرز", "cherry syrup"), (100, "g", "شوكولاتة مبشورة", "grated chocolate")],
  [S("اخفقي الكريمة مع السكر البودرة حتى تتماسك.", "Whip the cream with the icing sugar until firm.", 4),
   S("بلّلي طبقة الكيك الأولى بشراب الكرز، ثم افردي الكريمة والكرز.", "Moisten the first layer with cherry syrup, then spread cream and cherries."),
   S("ضعي الطبقة الثانية وبلّليها، وغطّي الكيكة كلها بالكريمة.", "Add the second layer, moisten it, and cover the whole cake in cream."),
   S("الصقي الشوكولاتة المبشورة على الجوانب وزيّنيها بالكرز، ثم بردّيها.", "Press grated chocolate on the sides, top with cherries and chill.", 60)])

R("yogurt-cake", "cake", "cake", "كيكة الزبادي", "Yogurt Cake", 50, 10, 1,
  [(1, "cup", "زبادي", "yogurt"), (3, "pc", "بيض", "eggs"), (1, "cup", "سكر", "sugar"), (0.5, "cup", "زيت", "oil"), (2, "cup", "دقيق", "flour"),
   (2, "tsp", "بيكنج باودر", "baking powder"), (1, "tbsp", "بشر ليمون", "lemon zest")],
  [S("سخّني الفرن على 180 درجة، واخلطي كل المكونات السائلة مع السكر.", "Preheat the oven to 180°C and whisk the wet ingredients with the sugar."),
   S("أضيفي الدقيق والبيكنج باودر وبشر الليمون.", "Fold in the flour, baking powder and zest."),
   S("اخبزيها حتى تنضج.", "Bake until done.", 35)])

R("oat-banana-healthy", "cake", "cake", "كيكة الشوفان والموز بدون سكر", "Sugar-Free Oat Banana Cake", 45, 8, 1,
  [(2, "cup", "شوفان مطحون", "ground oats"), (3, "pc", "موز ناضج", "ripe bananas"), (2, "pc", "بيض", "eggs"), (0.5, "cup", "زبادي", "yogurt"),
   (1, "tsp", "بيكنج باودر", "baking powder"), (1, "tsp", "قرفة", "cinnamon"), (0.25, "cup", "جوز", "walnuts")],
  [S("اهرسي الموز واخلطيه مع البيض والزبادي.", "Mash the bananas and whisk with the eggs and yogurt."),
   S("أضيفي الشوفان والبيكنج باودر والقرفة والجوز.", "Add the oats, baking powder, cinnamon and walnuts."),
   S("اخبزيها على 180 درجة حتى تنضج.", "Bake at 180°C until done.", 30)], tags=["healthy"])

R("molten-lava", "cake", "cup", "كيكة البركان", "Molten Lava Cake", 25, 4, 2,
  [(120, "g", "شوكولاتة داكنة", "dark chocolate"), (100, "g", "زبدة", "butter"), (2, "pc", "بيض", "eggs"), (2, "pc", "صفار بيض", "egg yolks"),
   (0.25, "cup", "سكر", "sugar"), (2, "tbsp", "دقيق", "flour")],
  [S("ذوّبي الشوكولاتة والزبدة معًا.", "Melt the chocolate and butter together."),
   S("اخفقي البيض والصفار والسكر حتى يثقل، ثم أضيفي الشوكولاتة والدقيق.", "Whisk the eggs, yolks and sugar until thick, then fold in the chocolate and flour."),
   S("وزّعيه في 4 قوالب مدهونة ومرشوشة بالكاكاو.", "Divide among 4 buttered, cocoa-dusted ramekins."),
   S("اخبزيها على 220 درجة حتى تثبت الأطراف ويبقى الوسط طريًا، واقلبيها فورًا.", "Bake at 220°C until the edges set but the centre is soft, then turn out at once.", 10)])

R("zebra-cake", "cake", "cake", "كيكة الزيبرا", "Zebra Cake", 55, 10, 2,
  [(4, "pc", "بيض", "eggs"), (1, "cup", "سكر", "sugar"), (1, "cup", "حليب", "milk"), (0.75, "cup", "زيت", "oil"), (2.5, "cup", "دقيق", "flour"),
   (1, "tbsp", "بيكنج باودر", "baking powder"), (3, "tbsp", "كاكاو", "cocoa")],
  [S("اعملي خليط كيك عادي من كل المكونات ما عدا الكاكاو، وقسّميه نصفين.", "Make a plain batter from everything but the cocoa and split it in two."),
   S("أضيفي الكاكاو لنصف واحد.", "Add the cocoa to one half."),
   S("صبّي ملعقتين من كل لون بالتبادل في منتصف القالب.", "Pour two spoons of each colour alternately into the middle of the tin."),
   S("اخبزيها على 175 درجة حتى تنضج.", "Bake at 175°C until done.", 45)])

R("coconut-cake", "cake", "cake", "كيكة جوز الهند", "Coconut Cake", 50, 10, 1,
  [(3, "pc", "بيض", "eggs"), (1, "cup", "سكر", "sugar"), (1, "cup", "حليب جوز هند", "coconut milk"), (0.5, "cup", "زيت", "oil"), (1, "cup", "جوز هند مبشور", "desiccated coconut"),
   (1.75, "cup", "دقيق", "flour"), (2, "tsp", "بيكنج باودر", "baking powder")],
  [S("اخفقي البيض والسكر، وأضيفي حليب جوز الهند والزيت.", "Whisk the eggs and sugar, then add the coconut milk and oil."),
   S("قلّبي الدقيق والبيكنج باودر وجوز الهند.", "Fold in the flour, baking powder and coconut."),
   S("اخبزيها على 175 درجة حتى تحمرّ.", "Bake at 175°C until golden.", 35)])

R("tiramisu-cake", "cake", "cake", "تيراميسو", "Tiramisu", 30, 8, 2,
  [(250, "g", "جبنة ماسكاربوني", "mascarpone"), (300, "ml", "كريمة خفق", "whipping cream"), (0.5, "cup", "سكر بودرة", "icing sugar"), (24, "pc", "بسكويت ليدي فينجرز", "ladyfingers"),
   (1.5, "cup", "قهوة قوية باردة", "strong cold coffee"), (2, "tbsp", "كاكاو", "cocoa")],
  [S("اخفقي الكريمة مع السكر، ثم أضيفي الماسكاربوني بلطف.", "Whip the cream with the sugar, then fold in the mascarpone."),
   S("اغمسي البسكويت في القهوة بسرعة ورصّيه في طبق.", "Dip the ladyfingers quickly in coffee and lay them in a dish."),
   S("افردي نصف الكريمة، ثم طبقة بسكويت أخرى، ثم باقي الكريمة.", "Spread half the cream, add another layer of biscuits, then the rest of the cream."),
   S("بردّيه 6 ساعات على الأقل ورشّي الكاكاو قبل التقديم.", "Chill at least 6 hours and dust with cocoa before serving.", 360)])

R("cupcakes-vanilla", "cake", "cake", "كب كيك الفانيليا", "Vanilla Cupcakes", 40, 12, 1,
  [(115, "g", "زبدة طرية", "soft butter"), (0.75, "cup", "سكر", "sugar"), (2, "pc", "بيض", "eggs"), (1.5, "cup", "دقيق", "flour"), (1.5, "tsp", "بيكنج باودر", "baking powder"),
   (0.5, "cup", "حليب", "milk"), (1, "tsp", "فانيليا", "vanilla"), (2, "cup", "كريمة زبدة للتزيين", "buttercream for topping")],
  [S("سخّني الفرن على 175 درجة وضعي الأكواب الورقية في القالب.", "Preheat the oven to 175°C and line a muffin tin."),
   S("اخفقي الزبدة والسكر، ثم البيض والفانيليا.", "Cream the butter and sugar, then beat in the eggs and vanilla."),
   S("أضيفي الدقيق والبيكنج باودر بالتبادل مع الحليب.", "Add the flour and baking powder alternately with the milk."),
   S("املئي الأكواب حتى ثلثيها واخبزيها.", "Fill the cases two-thirds full and bake.", 20),
   S("بعد أن تبرد تمامًا زيّنيها بكريمة الزبدة.", "Once completely cool, pipe on the buttercream.")])

R("brownies", "cake", "tray", "براونيز", "Fudgy Brownies", 40, 16, 1,
  [(200, "g", "شوكولاتة داكنة", "dark chocolate"), (150, "g", "زبدة", "butter"), (1, "cup", "سكر", "sugar"), (3, "pc", "بيض", "eggs"), (0.75, "cup", "دقيق", "flour"),
   (2, "tbsp", "كاكاو", "cocoa"), (1, "pinch", "ملح", "salt")],
  [S("سخّني الفرن على 175 درجة، وذوّبي الشوكولاتة والزبدة.", "Preheat the oven to 175°C and melt the chocolate and butter."),
   S("أضيفي السكر ثم البيض واحدة واحدة مع الخفق.", "Stir in the sugar, then beat in the eggs one at a time."),
   S("أضيفي الدقيق والكاكاو والملح وقلّبي حتى يختفي الدقيق.", "Fold in the flour, cocoa and salt until just combined."),
   S("اخبزيها في قالب مربع مبطن حتى يثبت الوجه ويبقى الداخل رطبًا.", "Bake in a lined square tin until the top sets but the inside stays fudgy.", 25)],
  tip=("أخرجيها والعود يحمل فتاتًا رطبًا؛ ستكمل النضج وهي تبرد.", "Take them out when a skewer shows moist crumbs; they finish setting as they cool."))

R("blondies", "cake", "tray", "بلونديز", "Blondies", 35, 16, 1,
  [(115, "g", "زبدة مذابة", "melted butter"), (1, "cup", "سكر بني", "brown sugar"), (1, "pc", "بيضة", "egg"), (1, "tsp", "فانيليا", "vanilla"), (1, "cup", "دقيق", "flour"),
   (0.5, "tsp", "بيكنج باودر", "baking powder"), (0.75, "cup", "شوكولاتة بيضاء", "white chocolate chips")],
  [S("اخلطي الزبدة والسكر البني، ثم البيضة والفانيليا.", "Mix the butter and brown sugar, then the egg and vanilla."),
   S("أضيفي الدقيق والبيكنج باودر والشوكولاتة.", "Stir in the flour, baking powder and chocolate."),
   S("اخبزيها على 175 درجة في قالب مربع.", "Bake at 175°C in a square tin.", 25)])

R("swiss-roll", "cake", "roll", "سويس رول بالمربى", "Jam Swiss Roll", 35, 8, 2,
  [(4, "pc", "بيض", "eggs"), (0.5, "cup", "سكر", "sugar"), (0.66, "cup", "دقيق", "flour"), (1, "tsp", "بيكنج باودر", "baking powder"), (1, "tsp", "فانيليا", "vanilla"),
   (0.5, "cup", "مربى فراولة", "strawberry jam")],
  [S("اخفقي البيض والسكر حتى يتضاعف ويثقل، ثم قلّبي الدقيق والبيكنج باودر.", "Whisk eggs and sugar until thick and doubled, then fold in the flour and baking powder.", 7),
   S("افرديه في صينية مبطنة واخبزيه على 190 درجة.", "Spread on a lined tray and bake at 190°C.", 10),
   S("اقلبيه على فوطة مرشوشة بالسكر ولفّيه وهو ساخن واتركيه يبرد ملفوفًا.", "Turn out onto a sugared towel, roll up while hot and cool rolled."),
   S("افتحيه وافردي المربى ثم أعيدي لفّه.", "Unroll, spread with jam and roll again.")])

R("pineapple-upside", "cake", "cake", "كيكة الأناناس المقلوبة", "Pineapple Upside-Down Cake", 55, 10, 2,
  [(60, "g", "زبدة", "butter"), (0.5, "cup", "سكر بني", "brown sugar"), (7, "pc", "حلقة أناناس معلب", "canned pineapple rings"), (2, "cup", "خليط كيك فانيليا", "vanilla cake batter")],
  [S("ذوّبي الزبدة مع السكر البني في قاع القالب.", "Melt the butter with the brown sugar in the base of the tin."),
   S("رصّي حلقات الأناناس فوقه.", "Arrange the pineapple rings on top."),
   S("اسكبي خليط الكيك عليها واخبزيها على 175 درجة.", "Pour the batter over and bake at 175°C.", 40),
   S("اتركيها 5 دقائق ثم اقلبيها على طبق.", "Rest 5 minutes, then turn out onto a plate.", 5)])

R("semolina-coconut-cake", "cake", "cake", "كيكة السميد بالحليب", "Milk Semolina Cake", 50, 10, 1,
  [(1, "cup", "سميد", "semolina"), (1, "cup", "دقيق", "flour"), (1, "cup", "سكر", "sugar"), (3, "pc", "بيض", "eggs"), (1, "cup", "حليب", "milk"), (0.5, "cup", "زيت", "oil"),
   (2, "tsp", "بيكنج باودر", "baking powder")],
  [S("اخفقي البيض والسكر، ثم أضيفي الحليب والزيت.", "Whisk the eggs and sugar, then add the milk and oil."),
   S("أضيفي السميد والدقيق والبيكنج باودر واتركي الخليط 10 دقائق.", "Add the semolina, flour and baking powder and rest the batter 10 minutes.", 10),
   S("اخبزيها على 180 درجة حتى تنضج.", "Bake at 180°C until done.", 35)])

R("pistachio-cake", "cake", "cake", "كيكة الفستق", "Pistachio Cake", 50, 10, 2,
  [(1, "cup", "فستق مطحون", "ground pistachios"), (1, "cup", "دقيق", "flour"), (1, "cup", "سكر", "sugar"), (3, "pc", "بيض", "eggs"), (0.5, "cup", "زيت", "oil"),
   (0.5, "cup", "زبادي", "yogurt"), (1.5, "tsp", "بيكنج باودر", "baking powder"), (1, "tsp", "ماء ورد", "rose water")],
  [S("اخفقي البيض والسكر، ثم الزيت والزبادي وماء الورد.", "Whisk the eggs and sugar, then add the oil, yogurt and rose water."),
   S("أضيفي الفستق والدقيق والبيكنج باودر.", "Fold in the pistachios, flour and baking powder."),
   S("اخبزيها على 175 درجة حتى تنضج.", "Bake at 175°C until done.", 35)])

R("chocolate-chip-loaf", "cake", "cake", "كيكة رقائق الشوكولاتة", "Chocolate Chip Loaf", 60, 10, 1,
  [(115, "g", "زبدة", "butter"), (0.75, "cup", "سكر", "sugar"), (2, "pc", "بيض", "eggs"), (0.5, "cup", "زبادي", "yogurt"), (1.75, "cup", "دقيق", "flour"),
   (1.5, "tsp", "بيكنج باودر", "baking powder"), (0.75, "cup", "قطع شوكولاتة", "chocolate chips")],
  [S("اخفقي الزبدة والسكر والبيض والزبادي.", "Beat the butter, sugar, eggs and yogurt."),
   S("أضيفي الدقيق والبيكنج باودر ثم الشوكولاتة.", "Fold in the flour, baking powder and chocolate."),
   S("اخبزيها في قالب مستطيل على 170 درجة.", "Bake in a loaf tin at 170°C.", 50)])

R("cinnamon-roll-cake", "cake", "cake", "كيكة السينابون", "Cinnamon Roll Cake", 50, 12, 2,
  [(3, "cup", "دقيق", "flour"), (1, "cup", "سكر", "sugar"), (1, "tbsp", "بيكنج باودر", "baking powder"), (1.5, "cup", "حليب", "milk"), (2, "pc", "بيض", "eggs"),
   (115, "g", "زبدة مذابة", "melted butter"), (0.5, "cup", "سكر بني", "brown sugar"), (1, "tbsp", "قرفة", "cinnamon"), (1, "cup", "سكر بودرة مع حليب للتغطية", "icing sugar and milk glaze")],
  [S("اخلطي الدقيق والسكر والبيكنج باودر مع الحليب والبيض ونصف الزبدة.", "Mix the flour, sugar and baking powder with the milk, eggs and half the butter."),
   S("اسكبيه في صينية. اخلطي باقي الزبدة مع السكر البني والقرفة ووزّعيه بخطوط ملتفة.", "Pour into a tray. Mix the rest of the butter with brown sugar and cinnamon and swirl over the top."),
   S("اخبزيها على 175 درجة.", "Bake at 175°C.", 30),
   S("اسكبي التغطية عليها وهي دافئة.", "Drizzle with the glaze while warm.")])

R("almond-cake", "cake", "cake", "كيكة اللوز بدون دقيق", "Flourless Almond Cake", 50, 8, 2,
  [(2, "cup", "لوز مطحون", "ground almonds"), (4, "pc", "بيض مفصول", "eggs, separated"), (0.75, "cup", "سكر", "sugar"), (1, "tbsp", "بشر برتقال", "orange zest"),
   (1, "tsp", "بيكنج باودر", "baking powder")],
  [S("اخفقي الصفار مع نصف السكر والبشر حتى يثقل، ثم أضيفي اللوز والبيكنج باودر.", "Whisk the yolks with half the sugar and zest until thick, then add the almonds and baking powder."),
   S("اخفقي البياض مع باقي السكر حتى يتماسك، وقلّبيه بلطف مع الخليط.", "Whisk the whites with the rest of the sugar to stiff peaks and fold in gently."),
   S("اخبزيها على 170 درجة حتى تنضج.", "Bake at 170°C until set.", 35)], tags=["healthy"])

R("milk-cake-caramel", "cake", "cake", "كيكة الحليب بالكراميل", "Caramel Milk Cake", 60, 12, 2,
  [(1, "pc", "كيكة إسفنجية في صينية", "sponge cake in a tray"), (1, "can", "حليب مكثف", "condensed milk"), (1, "cup", "حليب", "milk"), (1, "cup", "كريمة", "cream"),
   (0.5, "cup", "صوص كراميل", "caramel sauce")],
  [S("اخزي الكيكة الدافئة بالشوكة.", "Prick the warm cake all over."),
   S("اخلطي الحليب المكثف والحليب والكريمة واسكبيها عليها ببطء.", "Mix the condensed milk, milk and cream and pour over slowly."),
   S("بردّيها ثم غطّيها بصوص الكراميل.", "Chill, then cover with caramel sauce.", 180)])

R("strawberry-shortcake", "cake", "cake", "كيكة الفراولة بالكريمة", "Strawberry Cream Cake", 60, 10, 2,
  [(1, "pc", "كيكة فانيليا بطبقتين", "two-layer vanilla sponge"), (400, "ml", "كريمة خفق", "whipping cream"), (3, "tbsp", "سكر بودرة", "icing sugar"),
   (400, "g", "فراولة", "strawberries"), (0.5, "cup", "شراب سكر خفيف", "light sugar syrup")],
  [S("اخفقي الكريمة مع السكر البودرة حتى تتماسك.", "Whip the cream with the icing sugar until firm."),
   S("بلّلي الطبقة الأولى بالشراب، وافردي الكريمة وشرائح الفراولة.", "Moisten the first layer with syrup and spread with cream and sliced strawberries."),
   S("ضعي الطبقة الثانية وغطّي الكيكة بالكريمة، وزيّنيها بالفراولة.", "Add the second layer, cover in cream and decorate with strawberries."),
   S("بردّيها قبل التقديم.", "Chill before serving.", 60)])

R("gingerbread-cake", "cake", "cake", "كيكة الزنجبيل والعسل الأسود", "Gingerbread Molasses Cake", 55, 12, 2,
  [(2.5, "cup", "دقيق", "flour"), (1.5, "tsp", "بيكنج صودا", "baking soda"), (2, "tsp", "زنجبيل مطحون", "ground ginger"), (1, "tsp", "قرفة", "cinnamon"),
   (0.5, "cup", "زبدة", "butter"), (0.5, "cup", "سكر بني", "brown sugar"), (1, "pc", "بيضة", "egg"), (1, "cup", "عسل أسود (دبس قصب)", "molasses"), (1, "cup", "ماء ساخن", "hot water")],
  [S("اخفقي الزبدة والسكر والبيضة، ثم أضيفي العسل الأسود.", "Beat the butter, sugar and egg, then add the molasses."),
   S("أضيفي المكونات الجافة بالتبادل مع الماء الساخن.", "Add the dry ingredients alternately with the hot water."),
   S("اخبزيها على 175 درجة في صينية مربعة.", "Bake at 175°C in a square tin.", 40)])

R("japanese-cheesecake", "cake", "cake", "تشيز كيك ياباني قطني", "Japanese Cotton Cheesecake", 100, 8, 3,
  [(250, "g", "جبنة كريمية", "cream cheese"), (50, "g", "زبدة", "butter"), (100, "ml", "حليب", "milk"), (6, "pc", "بيض مفصول", "eggs, separated"),
   (60, "g", "دقيق", "flour"), (20, "g", "نشا", "cornstarch"), (140, "g", "سكر", "sugar"), (1, "tbsp", "عصير ليمون", "lemon juice")],
  [S("ذوّبي الجبنة والزبدة والحليب في حمام مائي حتى تنعم، واتركيها تبرد قليلًا.", "Melt the cream cheese, butter and milk over a water bath until smooth, and cool slightly."),
   S("أضيفي الصفار ثم الدقيق والنشا المنخولين والليمون.", "Whisk in the yolks, then the sifted flour, starch and lemon juice."),
   S("اخفقي البياض مع السكر تدريجيًا حتى قمم طرية ثابتة، وقلّبيه في الخليط على ثلاث مراحل.", "Whisk the whites, adding sugar gradually, to soft-firm peaks and fold in three batches."),
   S("اخبزيها في قالب مبطن داخل صينية ماء ساخن على 160 درجة ثم 140 درجة.", "Bake in a lined tin set in a hot water bath, 160°C then 140°C.", 70),
   S("اتركيها في الفرن المطفأ حتى تبرد تدريجيًا.", "Leave in the switched-off oven to cool slowly.", 30)])

R("olive-oil-orange-cake", "cake", "cake", "كيكة زيت الزيتون والبرتقال", "Olive Oil Orange Cake", 55, 10, 1,
  [(3, "pc", "بيض", "eggs"), (0.75, "cup", "سكر", "sugar"), (0.75, "cup", "زيت زيتون خفيف", "light olive oil"), (0.75, "cup", "عصير برتقال", "orange juice"),
   (1, "tbsp", "بشر برتقال", "orange zest"), (1.75, "cup", "دقيق", "flour"), (2, "tsp", "بيكنج باودر", "baking powder")],
  [S("اخفقي البيض والسكر حتى يبيض.", "Whisk the eggs and sugar until pale.", 4),
   S("أضيفي زيت الزيتون والعصير والبشر.", "Add the olive oil, juice and zest."),
   S("قلّبي الدقيق والبيكنج باودر واخبزيها على 175 درجة.", "Fold in the flour and baking powder and bake at 175°C.", 40)])
