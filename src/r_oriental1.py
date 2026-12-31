from lib import R, S, null

R("kunafa-cream", "oriental", "kunafa", "كنافة بالقشطة", "Kunafa with Cream", 60, 8, 2,
  [(500, "g", "عجينة كنافة", "kataifi (kunafa) dough"), (200, "g", "زبدة مذابة", "melted butter"), (500, "ml", "حليب", "milk"),
   (3, "tbsp", "نشا", "cornstarch"), (200, "ml", "كريمة طبخ", "cooking cream"), (1, "tbsp", "ماء ورد", "rose water"),
   (1.5, "cup", "قطر بارد", "cold sugar syrup"), (0.25, "cup", "فستق مجروش", "crushed pistachios")],
  [S("سخّني الفرن على 180 درجة. افرمي عجينة الكنافة بيديك وقطّعيها قطعًا صغيرة.", "Preheat the oven to 180°C. Pull the kunafa dough apart and cut it into short strands."),
   S("اخلطي العجينة مع الزبدة جيدًا حتى تتشرب كل الخيوط.", "Rub the dough with the butter until every strand is coated."),
   S("للقشطة: اخلطي الحليب والنشا على النار مع التحريك حتى يثقل، ثم أضيفي الكريمة وماء الورد واتركيها تبرد قليلًا.", "For the filling: stir milk and cornstarch over medium heat until thick, then add the cream and rose water and let it cool a little.", 8),
   S("افردي نصف العجينة في صينية مدهونة واضغطيها، ثم ضعي القشطة وغطّيها بباقي العجينة.", "Press half the dough into a buttered tray, spread the filling, and cover with the rest of the dough."),
   S("اخبزيها حتى يصبح لونها ذهبيًا من الأسفل والأعلى.", "Bake until golden on the bottom and top.", 40),
   S("اسكبي القطر البارد عليها وهي ساخنة، وزيّنيها بالفستق.", "Pour the cold syrup over the hot kunafa and sprinkle with pistachios.")],
  tip=("القطر البارد على الكنافة الساخنة هو سرّ القرمشة.", "Cold syrup on hot kunafa is what keeps it crisp."))

R("basbousa", "oriental", "tray", "بسبوسة بالقشطة", "Basbousa with Cream", 45, 12, 1,
  [(2, "cup", "سميد خشن", "coarse semolina"), (1, "cup", "سكر", "sugar"), (1, "cup", "زبادي", "plain yogurt"), (0.75, "cup", "زبدة مذابة", "melted butter"),
   (1, "tsp", "بيكنج باودر", "baking powder"), (0.5, "cup", "جوز هند مبشور", "desiccated coconut"), (1.5, "cup", "قطر بارد", "cold sugar syrup"),
   (24, "pc", "حبة لوز", "almonds")],
  [S("سخّني الفرن على 180 درجة وادهني صينية متوسطة بالطحينة أو الزبدة.", "Preheat the oven to 180°C and grease a medium tray with tahini or butter."),
   S("اخلطي السميد والسكر وجوز الهند والبيكنج باودر، ثم أضيفي الزبدة والزبادي وقلّبي بلطف.", "Mix semolina, sugar, coconut and baking powder, then fold in the butter and yogurt."),
   S("افردي الخليط في الصينية وسوّي سطحه، ثم قطّعيه مربعات وضعي حبة لوز على كل مربع.", "Spread in the tray, smooth the top, score into squares and press an almond into each."),
   S("اخبزيها حتى يصبح سطحها ذهبيًا.", "Bake until golden.", 30),
   S("اسكبي القطر البارد فورًا واتركيها تتشربه قبل التقديم.", "Pour the cold syrup over at once and let it soak in before serving.", 15)])

R("om-ali", "oriental", "pie", "أم علي", "Om Ali", 35, 6, 1,
  [(300, "g", "عجينة باف باستري أو كرواسون", "puff pastry or croissants"), (1, "l", "حليب", "milk"), (0.5, "cup", "سكر", "sugar"),
   (1, "tsp", "فانيليا", "vanilla"), (200, "ml", "كريمة خفق", "whipping cream"), (0.5, "cup", "مكسرات مشكلة", "mixed nuts"), (0.25, "cup", "زبيب", "raisins"),
   (0.25, "cup", "جوز هند", "desiccated coconut")],
  [S("اخبزي الباف باستري حتى يحمرّ ثم كسّريه قطعًا، أو استخدمي كرواسون جاهزًا.", "Bake the puff pastry until golden and break it up, or use ready croissants.", 15),
   S("ضعي القطع في طبق فرن ووزّعي فوقها المكسرات والزبيب وجوز الهند.", "Put the pieces in an oven dish and scatter over the nuts, raisins and coconut."),
   S("سخّني الحليب مع السكر والفانيليا حتى يغلي، واسكبيه على الخليط.", "Bring the milk, sugar and vanilla to the boil and pour it over."),
   S("اخفقي الكريمة قليلًا وافرديها على الوجه، ثم أدخليها الشواية حتى يحمرّ الوجه.", "Lightly whip the cream, spread it on top and grill until browned.", 10)])

R("qatayef-nuts", "oriental", "roll", "قطايف بالمكسرات", "Qatayef with Nuts", 60, 6, 2,
  [(1, "cup", "دقيق", "flour"), (0.5, "cup", "سميد ناعم", "fine semolina"), (1.75, "cup", "ماء دافئ", "warm water"), (1, "tsp", "خميرة فورية", "instant yeast"),
   (1, "tbsp", "سكر", "sugar"), (1, "tsp", "بيكنج باودر", "baking powder"), (1.5, "cup", "جوز ولوز مجروش", "chopped walnuts and almonds"),
   (1, "tsp", "قرفة", "cinnamon"), (1, "cup", "قطر", "sugar syrup")],
  [S("اخلطي الدقيق والسميد والخميرة والسكر والبيكنج باودر مع الماء حتى تحصلي على عجينة سائلة ناعمة، واتركيها ترتاح.", "Whisk flour, semolina, yeast, sugar and baking powder with the water into a smooth batter and let it rest.", 30),
   S("صبّي دوائر صغيرة على مقلاة ساخنة غير لاصقة، واتركيها حتى تظهر الثقوب ويجف الوجه دون قلب.", "Pour small rounds onto a hot non-stick pan and cook on one side only until bubbles form and the top dries."),
   S("اخلطي المكسرات مع القرفة وملعقتين من القطر.", "Mix the nuts with the cinnamon and two spoons of syrup."),
   S("احشي كل قطعة وأغلقيها جيدًا بالضغط على الأطراف.", "Fill each round and pinch the edges firmly shut."),
   S("اقليها أو اخبزيها مدهونة بالزبدة حتى تحمرّ، ثم اغمسيها في القطر.", "Fry, or brush with butter and bake, until golden, then dip in syrup.", 12)])

R("luqaimat", "oriental", "ball", "لقيمات", "Luqaimat", 75, 8, 2,
  [(2, "cup", "دقيق", "flour"), (1, "tbsp", "نشا", "cornstarch"), (1, "tbsp", "خميرة فورية", "instant yeast"), (1, "tbsp", "سكر", "sugar"),
   (0.25, "tsp", "زعفران مطحون", "ground saffron"), (0.5, "tsp", "هيل", "cardamom"), (1.5, "cup", "ماء دافئ", "warm water"), (null, "pc", "زيت للقلي", "oil for frying"),
   (0.5, "cup", "دبس التمر", "date syrup")],
  [S("اخلطي المكونات الجافة ثم أضيفي الماء تدريجيًا حتى تصبح العجينة لزجة وطرية.", "Mix the dry ingredients, then add the water little by little to get a soft, sticky batter."),
   S("غطّيها واتركيها تتخمر حتى يتضاعف حجمها.", "Cover and leave to rise until doubled.", 45),
   S("سخّني الزيت على نار متوسطة، واعصري العجينة من يدك كرات صغيرة بمساعدة ملعقة مبللة.", "Heat the oil over medium heat and squeeze small balls of batter through your fist, using a wet spoon."),
   S("قلّبيها حتى تصبح ذهبية ومقرمشة من كل الجهات.", "Turn them until golden and crisp all over.", 5),
   S("صفّيها واسكبي عليها دبس التمر أو القطر وزيّنيها بالسمسم.", "Drain and drizzle with date syrup or sugar syrup, and sprinkle with sesame.")],
  tip=("إذا كانت الكرات غير منتظمة فزيدي الماء قليلًا؛ العجينة يجب أن تكون رخوة.", "If the balls are uneven, add a little more water; the batter should be loose."))

R("baklava", "oriental", "tray", "بقلاوة", "Baklava", 90, 16, 3,
  [(500, "g", "عجينة فيلو", "filo pastry"), (250, "g", "زبدة مذابة", "melted butter"), (300, "g", "جوز أو فستق مجروش", "chopped walnuts or pistachios"),
   (2, "tbsp", "سكر", "sugar"), (1, "tsp", "قرفة", "cinnamon"), (2, "cup", "قطر بارد", "cold sugar syrup")],
  [S("سخّني الفرن على 170 درجة وادهني صينية بالزبدة.", "Preheat the oven to 170°C and butter a tray."),
   S("رصّي نصف أوراق الفيلو واحدة فوق الأخرى مع دهن كل ورقة بالزبدة.", "Layer half the filo sheets, brushing each with butter."),
   S("وزّعي المكسرات المخلوطة بالسكر والقرفة، ثم غطّيها بباقي الأوراق مع الدهن.", "Spread the nuts mixed with sugar and cinnamon, then layer the remaining sheets, buttering each."),
   S("قطّعيها معيّنات بسكين حاد حتى القاع، واسكبي باقي الزبدة على الوجه.", "Cut into diamonds right to the bottom and pour the rest of the butter on top."),
   S("اخبزيها حتى تصبح ذهبية ومقرمشة.", "Bake until deep golden and crisp.", 50),
   S("اسكبي القطر البارد عليها وهي ساخنة، واتركيها عدة ساعات قبل التقديم.", "Pour the cold syrup over while hot and leave for a few hours before serving.")])

R("maamoul-dates", "oriental", "cookie", "معمول بالتمر", "Date Maamoul", 70, 30, 2,
  [(3, "cup", "سميد", "semolina"), (1, "cup", "دقيق", "flour"), (1, "cup", "زبدة مذابة", "melted butter"), (0.5, "cup", "حليب دافئ", "warm milk"),
   (1, "tsp", "خميرة فورية", "instant yeast"), (2, "tbsp", "سكر", "sugar"), (1, "tsp", "محلب", "mahlab"), (500, "g", "عجوة تمر", "date paste"),
   (1, "tsp", "هيل", "cardamom")],
  [S("افركي السميد والدقيق مع الزبدة جيدًا، وغطّيه واتركيه عدة ساعات أو ليلة.", "Rub the semolina and flour with the butter, cover and leave for a few hours or overnight."),
   S("أضيفي السكر والمحلب والخميرة المذابة في الحليب، واعجني بخفة دون إفراط.", "Add the sugar, mahlab and yeast dissolved in milk, and knead lightly without overworking."),
   S("اعجني العجوة مع الهيل وشكّليها كرات صغيرة.", "Knead the date paste with cardamom and roll into small balls."),
   S("احشي كل قطعة عجين بكرة تمر، واكبسيها في قالب المعمول.", "Wrap each date ball in dough and press into a maamoul mould."),
   S("اخبزيها على 200 درجة حتى يحمرّ أسفلها قليلًا، ورشّي عليها السكر الناعم بعد أن تبرد.", "Bake at 200°C until lightly golden underneath, and dust with icing sugar once cool.", 15)])

R("ghraybeh", "oriental", "cookie", "غريبة", "Ghraybeh", 35, 25, 1,
  [(1, "cup", "سمن أو زبدة طرية", "soft ghee or butter"), (1, "cup", "سكر بودرة", "icing sugar"), (2.5, "cup", "دقيق", "flour"), (25, "pc", "حبة فستق", "pistachios")],
  [S("اخفقي السمن مع السكر البودرة حتى يصبح أبيض وكريميًا.", "Beat the ghee with the icing sugar until pale and creamy.", 5),
   S("أضيفي الدقيق تدريجيًا حتى تتماسك عجينة ناعمة لا تلتصق باليد.", "Add the flour gradually until you get a smooth dough that doesn't stick."),
   S("شكّليها كرات أو حلقات صغيرة وضعي حبة فستق في كل واحدة.", "Shape into small balls or rings and press a pistachio into each."),
   S("اخبزيها على 160 درجة حتى تثبت دون أن يتغير لونها.", "Bake at 160°C until set but still pale.", 15),
   S("اتركيها تبرد تمامًا في الصينية قبل نقلها لأنها هشة.", "Leave to cool completely on the tray; they are fragile when warm.")])

R("muhallebi-rose", "oriental", "cup", "مهلبية بالورد", "Rose Muhallebi", 20, 6, 1,
  [(1, "l", "حليب", "milk"), (0.5, "cup", "نشا", "cornstarch"), (0.75, "cup", "سكر", "sugar"), (1, "tbsp", "ماء ورد", "rose water"),
   (0.25, "cup", "فستق مجروش", "crushed pistachios")],
  [S("ذوّبي النشا في كوب من الحليب البارد.", "Dissolve the cornstarch in a cup of the cold milk."),
   S("سخّني باقي الحليب مع السكر، ثم أضيفي النشا وحرّكي باستمرار حتى يثقل ويغلي.", "Heat the rest of the milk with the sugar, add the starch mix and stir constantly until thick and bubbling.", 8),
   S("ارفعيها عن النار وأضيفي ماء الورد، ثم وزّعيها في أكواب.", "Take off the heat, add the rose water and pour into cups."),
   S("بردّيها في الثلاجة وزيّنيها بالفستق قبل التقديم.", "Chill and top with pistachios before serving.", 120)], tags=["quick"])

R("roz-bel-laban", "oriental", "cup", "أرز باللبن", "Rice Pudding", 50, 6, 1,
  [(0.75, "cup", "أرز مصري", "short-grain rice"), (2, "cup", "ماء", "water"), (1, "l", "حليب", "milk"), (0.75, "cup", "سكر", "sugar"),
   (1, "tbsp", "نشا", "cornstarch"), (1, "tsp", "فانيليا", "vanilla"), (1, "tsp", "قرفة", "cinnamon")],
  [S("اغسلي الأرز واسلقيه في الماء حتى يتشربه.", "Rinse the rice and simmer it in the water until absorbed.", 15),
   S("أضيفي الحليب واتركيه على نار هادئة مع التحريك حتى ينضج الأرز تمامًا.", "Add the milk and cook gently, stirring, until the rice is very soft.", 25),
   S("أضيفي السكر والنشا المذاب في قليل من الحليب وحرّكي حتى يثقل.", "Add the sugar and the starch mixed with a little milk, and stir until thick.", 5),
   S("أضيفي الفانيليا ووزّعيه في أطباق، وزيّنيه بالقرفة أو المكسرات بعد أن يبرد.", "Add the vanilla, pour into bowls and top with cinnamon or nuts once cool.")])

R("halawet-el-jibn", "oriental", "roll", "حلاوة الجبن", "Halawet el Jibn", 50, 8, 3,
  [(250, "g", "جبنة عكاوي منزوعة الملح", "desalted akkawi cheese"), (0.75, "cup", "سميد ناعم", "fine semolina"), (0.5, "cup", "سكر", "sugar"),
   (0.5, "cup", "ماء", "water"), (1, "tbsp", "ماء ورد", "rose water"), (300, "g", "قشطة", "clotted cream (ashta)"), (1, "cup", "قطر", "sugar syrup"),
   (0.25, "cup", "فستق مجروش", "crushed pistachios")],
  [S("انقعي الجبنة المقطعة في الماء وغيّريه عدة مرات حتى يزول الملح.", "Soak the sliced cheese in water, changing it several times, until no longer salty.", 60),
   S("اغلي الماء مع السكر، وأضيفي الجبنة وحرّكي حتى تذوب تمامًا.", "Boil the water with the sugar, add the cheese and stir until fully melted."),
   S("أضيفي السميد تدريجيًا مع التحريك القوي حتى تتكون عجينة مطاطية تترك جوانب القدر.", "Add the semolina gradually, stirring hard, until a stretchy dough pulls away from the pan.", 5),
   S("افرديها رقيقة بين ورقتي زبدة مدهونتين بالقطر واتركيها تبرد.", "Roll thin between two sheets of baking paper brushed with syrup, and let it cool."),
   S("قطّعيها مستطيلات واحشيها بالقشطة ولفّيها، ثم زيّنيها بالفستق واسكبي القطر.", "Cut into rectangles, fill with ashta and roll, then top with pistachios and syrup.")])

R("knafeh-nabulsi", "oriental", "kunafa", "كنافة نابلسية بالجبن", "Nabulsi Cheese Kunafa", 50, 8, 2,
  [(500, "g", "عجينة كنافة ناعمة", "fine kunafa dough"), (200, "g", "زبدة مذابة", "melted butter"), (500, "g", "جبنة نابلسية أو موزاريلا منزوعة الملح", "desalted nabulsi cheese or mozzarella"),
   (1, "tsp", "صبغة كنافة برتقالية", "orange kunafa colouring"), (1.5, "cup", "قطر", "sugar syrup"), (0.25, "cup", "فستق مجروش", "crushed pistachios")],
  [S("افرمي العجينة ناعمة في محضرة الطعام، واخلطيها مع الزبدة والصبغة.", "Pulse the dough fine in a food processor and mix with the butter and colouring."),
   S("اضغطيها جيدًا في صينية مستديرة.", "Press it firmly into a round tray."),
   S("وزّعي الجبنة المبشورة فوقها بالتساوي.", "Spread the grated cheese evenly on top."),
   S("اطهيها على نار هادئة على الموقد، أو في الفرن على 200 درجة، حتى تذوب الجبنة ويتحمص القاع.", "Cook over a low flame, or bake at 200°C, until the cheese melts and the base crisps.", 20),
   S("اقلبيها على طبق التقديم واسكبي القطر وزيّنيها بالفستق، وقدّميها ساخنة.", "Turn out onto a plate, pour over the syrup, sprinkle pistachios and serve hot.")])

R("zalabia", "oriental", "donut", "زلابية", "Zalabia", 60, 8, 2,
  [(2, "cup", "دقيق", "flour"), (1, "tbsp", "خميرة فورية", "instant yeast"), (1, "tsp", "سكر", "sugar"), (1.5, "cup", "ماء دافئ", "warm water"),
   (0.25, "tsp", "ملح", "salt"), (null, "pc", "زيت للقلي", "oil for frying"), (1.5, "cup", "قطر بارد", "cold sugar syrup")],
  [S("اخلطي الدقيق والخميرة والسكر والملح، وأضيفي الماء حتى تصبح العجينة كثيفة ولزجة.", "Mix flour, yeast, sugar and salt, then add the water to make a thick, sticky batter."),
   S("غطّيها واتركيها تتخمر حتى تتضاعف.", "Cover and leave to double in size.", 40),
   S("أسقطي ملاعق صغيرة منها في زيت ساخن على نار متوسطة.", "Drop small spoonfuls into hot oil over medium heat."),
   S("قلّبيها حتى تنتفخ ويصبح لونها ذهبيًا.", "Turn them until puffed and golden.", 5),
   S("ارفعيها واغمسيها مباشرة في القطر البارد.", "Lift out and dip straight into the cold syrup.")])

R("mafroukeh", "oriental", "tray", "مفروكة", "Mafroukeh", 40, 8, 2,
  [(1, "cup", "سميد ناعم", "fine semolina"), (100, "g", "زبدة", "butter"), (1, "cup", "قطر", "sugar syrup"), (1, "tbsp", "ماء ورد", "rose water"),
   (300, "g", "قشطة", "clotted cream (ashta)"), (0.5, "cup", "فستق وصنوبر", "pistachios and pine nuts")],
  [S("حمّصي السميد مع الزبدة على نار هادئة مع التحريك حتى يصبح لونه ذهبيًا فاتحًا.", "Toast the semolina in the butter over low heat, stirring, until light golden.", 10),
   S("أضيفي القطر وماء الورد وحرّكي حتى يتشرب ويتماسك.", "Add the syrup and rose water and stir until absorbed and firm.", 3),
   S("افرديه في طبق التقديم واتركيه يبرد قليلًا.", "Spread in a serving dish and let it cool a little."),
   S("وزّعي القشطة على الوجه وزيّنيه بالمكسرات المحمصة.", "Cover with ashta and top with toasted nuts.")])

R("sahlab", "oriental", "cup", "سحلب ساخن", "Hot Sahlab", 15, 4, 1,
  [(1, "l", "حليب", "milk"), (3, "tbsp", "بودرة سحلب أو نشا", "sahlab powder or cornstarch"), (0.33, "cup", "سكر", "sugar"),
   (1, "tsp", "ماء ورد", "rose water"), (1, "tsp", "قرفة", "cinnamon"), (0.25, "cup", "مكسرات وجوز هند", "nuts and coconut")],
  [S("اخلطي البودرة مع السكر وقليل من الحليب البارد.", "Mix the powder with the sugar and a little cold milk."),
   S("سخّني باقي الحليب وأضيفي الخليط مع التحريك المستمر حتى يثقل.", "Heat the rest of the milk and whisk in the mixture until thick.", 7),
   S("أضيفي ماء الورد وقدّميه ساخنًا بالقرفة والمكسرات وجوز الهند.", "Add the rose water and serve hot with cinnamon, nuts and coconut.")], tags=["quick"])

R("aish-el-saraya", "oriental", "tray", "عيش السرايا", "Aish el Saraya", 40, 8, 1,
  [(250, "g", "توست بدون أطراف", "crustless toast bread"), (1.5, "cup", "قطر كراميل", "caramel syrup"), (500, "ml", "حليب", "milk"),
   (3, "tbsp", "نشا", "cornstarch"), (3, "tbsp", "سكر", "sugar"), (200, "ml", "كريمة", "cream"), (0.25, "cup", "فستق مجروش", "crushed pistachios")],
  [S("حمّصي التوست في الفرن حتى يجف، وضعيه في طبق.", "Toast the bread in the oven until dry and lay it in a dish.", 10),
   S("اسكبي قطر الكراميل الساخن عليه حتى يتشربه تمامًا.", "Pour the hot caramel syrup over until it is fully soaked."),
   S("اطهي الحليب مع النشا والسكر حتى يثقل، ثم أضيفي الكريمة.", "Cook the milk with the starch and sugar until thick, then stir in the cream.", 8),
   S("افردي الكريمة على التوست، وبردّيها ثم زيّنيها بالفستق.", "Spread the cream over the bread, chill, and top with pistachios.", 120)])

R("meshabek", "oriental", "donut", "مشبك", "Meshabek", 50, 8, 3,
  [(1, "cup", "دقيق", "flour"), (0.25, "cup", "نشا", "cornstarch"), (0.25, "cup", "زبادي", "yogurt"), (0.5, "tsp", "خميرة", "yeast"),
   (0.75, "cup", "ماء", "water"), (null, "pc", "صبغة طعام", "food colouring"), (null, "pc", "زيت للقلي", "oil for frying"), (1.5, "cup", "قطر بارد", "cold syrup")],
  [S("اخلطي كل المكونات حتى تحصلي على عجينة ناعمة متوسطة الكثافة، واتركيها ترتاح.", "Whisk everything into a smooth, medium-thick batter and let it rest.", 30),
   S("ضعيها في زجاجة ضغط أو كيس حلواني بفتحة صغيرة.", "Put it in a squeeze bottle or a piping bag with a small hole."),
   S("ارسمي حلقات متشابكة في زيت ساخن.", "Pipe looping spirals into hot oil."),
   S("اقليها حتى تصبح مقرمشة ثم اغمسيها في القطر البارد.", "Fry until crisp, then dip in the cold syrup.", 3)])

R("kleicha", "oriental", "roll", "كليجة بالتمر", "Date Kleicha", 60, 24, 2,
  [(3, "cup", "دقيق", "flour"), (1, "cup", "زبدة مذابة", "melted butter"), (0.5, "cup", "حليب دافئ", "warm milk"), (1, "tsp", "خميرة", "yeast"),
   (1, "tsp", "هيل", "cardamom"), (0.5, "tsp", "زعفران", "saffron"), (400, "g", "عجوة تمر", "date paste"), (1, "pc", "صفار بيض للدهن", "egg yolk for glazing")],
  [S("اعجني الدقيق مع الزبدة والحليب والخميرة والهيل والزعفران حتى تصبح عجينة طرية، واتركيها ترتاح.", "Knead the flour with butter, milk, yeast, cardamom and saffron into a soft dough and let it rest.", 30),
   S("افردي العجينة مستطيلًا وغطّيها بطبقة من التمر المفرود.", "Roll the dough into a rectangle and cover with a thin layer of date paste."),
   S("لفّيها كالرول واقطعيها شرائح، أو شكّليها أقراصًا محشوة.", "Roll it up and slice, or shape into filled discs."),
   S("ادهنيها بالصفار واخبزيها على 180 درجة حتى تحمرّ.", "Brush with yolk and bake at 180°C until golden.", 20)])

R("sfouf", "oriental", "tray", "صفوف", "Sfouf (Turmeric Cake)", 45, 12, 1,
  [(2, "cup", "سميد", "semolina"), (1, "cup", "دقيق", "flour"), (1.25, "cup", "سكر", "sugar"), (1.5, "tsp", "كركم", "turmeric"),
   (1.5, "tsp", "بيكنج باودر", "baking powder"), (0.75, "cup", "زيت", "oil"), (1.5, "cup", "حليب", "milk"), (1, "tbsp", "طحينة للصينية", "tahini for the tin"),
   (2, "tbsp", "صنوبر", "pine nuts")],
  [S("سخّني الفرن على 180 درجة وادهني الصينية بالطحينة.", "Preheat the oven to 180°C and grease the tin with tahini."),
   S("اخلطي المكونات الجافة، ثم أضيفي الزيت والحليب وقلّبي حتى يتجانس.", "Mix the dry ingredients, then add the oil and milk and stir until smooth."),
   S("اسكبي الخليط في الصينية ورشّي الصنوبر على الوجه.", "Pour into the tin and scatter the pine nuts on top."),
   S("اخبزيه حتى يخرج عود الاختبار نظيفًا، واتركيه يبرد قبل التقطيع.", "Bake until a skewer comes out clean and cool before cutting.", 35)])

R("halawa-shamia", "oriental", "tray", "حلاوة السميد", "Semolina Halawa", 30, 8, 1,
  [(1, "cup", "سميد خشن", "coarse semolina"), (100, "g", "زبدة", "butter"), (2, "cup", "حليب", "milk"), (0.75, "cup", "سكر", "sugar"),
   (0.5, "tsp", "هيل", "cardamom"), (0.25, "cup", "مكسرات محمصة", "toasted nuts")],
  [S("حمّصي السميد في الزبدة حتى يصبح ذهبيًا وتفوح رائحته.", "Toast the semolina in the butter until golden and fragrant.", 10),
   S("سخّني الحليب مع السكر والهيل حتى يذوب السكر.", "Warm the milk with the sugar and cardamom until the sugar dissolves."),
   S("اسكبيه على السميد بحذر مع التحريك حتى يتشرب ويتماسك.", "Pour it carefully into the semolina, stirring until absorbed and thick.", 5),
   S("شكّليها في قالب أو طبق، وزيّنيها بالمكسرات وقدّميها دافئة.", "Press into a mould or dish, top with nuts and serve warm.")])

R("atayef-asafiri", "oriental", "roll", "قطايف عصافيري بالقشطة", "Atayef Asafiri with Ashta", 40, 6, 2,
  [(20, "pc", "قرص قطايف صغير", "small qatayef rounds"), (300, "g", "قشطة", "ashta (clotted cream)"), (0.25, "cup", "فستق ناعم", "ground pistachios"),
   (0.5, "cup", "قطر", "sugar syrup")],
  [S("أغلقي نصف كل قرص قطايف بالضغط على الحافة لتصنعي مخروطًا مفتوحًا.", "Pinch half the edge of each round shut to make an open cone."),
   S("احشيها بالقشطة باستخدام كيس حلواني.", "Pipe ashta into each cone."),
   S("اغمسي الطرف المفتوح في الفستق المطحون.", "Dip the open end in ground pistachios."),
   S("رصّيها في طبق واسكبي القطر عليها عند التقديم.", "Arrange on a plate and drizzle with syrup to serve.")], tags=["quick"])

R("lugaimat-dates-balls", "oriental", "ball", "كرات التمر بالسمسم", "Date and Sesame Balls", 15, 20, 1,
  [(400, "g", "تمر منزوع النوى", "pitted dates"), (0.5, "cup", "شوفان", "oats"), (2, "tbsp", "طحينة", "tahini"), (0.5, "tsp", "هيل", "cardamom"),
   (0.5, "cup", "سمسم محمص", "toasted sesame")],
  [S("افرمي التمر في محضرة الطعام حتى يصبح عجينة.", "Blitz the dates into a paste in a food processor."),
   S("أضيفي الشوفان والطحينة والهيل واعجني حتى يتماسك.", "Add the oats, tahini and cardamom and work until it holds together."),
   S("شكّليها كرات صغيرة ودحرجيها في السمسم.", "Roll into small balls and coat in sesame."),
   S("احفظيها في الثلاجة في علبة محكمة.", "Keep in an airtight box in the fridge.")], tags=["healthy"])

R("shaabiyat", "oriental", "tray", "شعيبيات بالقشطة", "Shaabiyat with Ashta", 50, 12, 2,
  [(12, "pc", "ورقة فيلو", "filo sheets"), (150, "g", "زبدة مذابة", "melted butter"), (400, "g", "قشطة", "ashta (clotted cream)"), (1, "cup", "قطر بارد", "cold syrup"),
   (0.25, "cup", "فستق مجروش", "crushed pistachios")],
  [S("سخّني الفرن على 180 درجة. ادهني ورقتي فيلو بالزبدة وضعي إحداهما فوق الأخرى.", "Preheat the oven to 180°C. Butter two filo sheets and stack them."),
   S("قطّعيها مربعات، وضعي ملعقة قشطة في وسط كل مربع.", "Cut into squares and put a spoonful of ashta in the middle of each."),
   S("اطوي المربع مثلثًا واضغطي الأطراف، ثم رصّيها في صينية وادهنيها بالزبدة.", "Fold into triangles, press the edges, arrange in a tray and brush with butter."),
   S("اخبزيها حتى تحمرّ، ثم اسكبي القطر البارد وزيّنيها بالفستق.", "Bake until golden, then pour over the cold syrup and sprinkle with pistachios.", 25)])

R("muhalabia-mango", "oriental", "cup", "مهلبية المانجو", "Mango Muhallebi", 20, 6, 1,
  [(500, "ml", "حليب", "milk"), (4, "tbsp", "نشا", "cornstarch"), (0.5, "cup", "سكر", "sugar"), (2, "cup", "مانجو مهروس", "mango purée"),
   (1, "tbsp", "عصير ليمون", "lemon juice")],
  [S("اطهي الحليب مع 3 ملاعق نشا ونصف السكر حتى يثقل، ووزّعيه في أكواب واتركيه يبرد.", "Cook the milk with 3 spoons of starch and half the sugar until thick, pour into cups and let it set.", 7),
   S("اطهي المانجو مع باقي السكر والنشا والليمون حتى يثقل قليلًا.", "Cook the mango with the remaining sugar, starch and lemon until lightly thick.", 5),
   S("اسكبي طبقة المانجو فوق المهلبية وبردّيها.", "Pour the mango layer over the pudding and chill.", 90)], tags=["quick"])

R("ataif-cheese", "oriental", "roll", "قطايف بالجبن", "Cheese Qatayef", 45, 6, 2,
  [(20, "pc", "قرص قطايف كبير", "large qatayef rounds"), (300, "g", "جبنة عكاوي منزوعة الملح", "desalted akkawi cheese"), (100, "g", "موزاريلا", "mozzarella"),
   (60, "g", "زبدة مذابة", "melted butter"), (1, "cup", "قطر", "sugar syrup")],
  [S("اخلطي الجبنتين بعد تقطيعهما قطعًا صغيرة.", "Mix the two cheeses, cut small."),
   S("احشي كل قرص وأغلقيه جيدًا على شكل هلال.", "Fill each round and seal it into a half-moon."),
   S("رصّيها في صينية وادهنيها بالزبدة، واخبزيها على 200 درجة حتى تحمرّ.", "Arrange on a tray, brush with butter and bake at 200°C until golden.", 15),
   S("اغمسيها في القطر وقدّميها ساخنة.", "Dip in syrup and serve hot.")])

R("ghoriba-coconut", "oriental", "cookie", "غريبة جوز الهند", "Coconut Ghoriba", 30, 24, 1,
  [(2, "cup", "جوز هند مبشور", "desiccated coconut"), (0.75, "cup", "سكر", "sugar"), (2, "pc", "بيض", "eggs"), (2, "tbsp", "دقيق", "flour"),
   (1, "tsp", "بيكنج باودر", "baking powder"), (1, "tsp", "فانيليا", "vanilla")],
  [S("اخلطي كل المكونات حتى تتماسك، واتركيها 10 دقائق ليتشرب جوز الهند البيض.", "Mix everything and leave for 10 minutes so the coconut soaks up the egg.", 10),
   S("شكّليها كرات صغيرة وضعيها على صينية مبطنة.", "Shape into small balls and place on a lined tray."),
   S("اخبزيها على 170 درجة حتى تحمرّ أطرافها.", "Bake at 170°C until the edges are golden.", 15)])

R("kahk", "oriental", "cookie", "كعك العيد", "Eid Kahk", 90, 40, 3,
  [(1, "kg", "دقيق", "flour"), (600, "g", "سمن مذاب ساخن", "hot melted ghee"), (1, "tbsp", "خميرة", "yeast"), (1, "cup", "حليب دافئ", "warm milk"),
   (2, "tbsp", "سمسم", "sesame"), (1, "tbsp", "ريحة الكعك", "kahk spice"), (300, "g", "ملبن أو عجوة", "turkish delight or date paste"), (1, "cup", "سكر بودرة", "icing sugar")],
  [S("اسكبي السمن الساخن على الدقيق وافركيه جيدًا حتى يتشربه، واتركيه يبرد.", "Pour the hot ghee over the flour, rub it in well and let it cool."),
   S("أضيفي السمسم والريحة والخميرة المذابة في الحليب، واعجني حتى تتماسك عجينة طرية.", "Add the sesame, spice and yeast dissolved in milk, and knead into a soft dough."),
   S("قطّعيها كرات واحشيها بالملبن أو العجوة، وانقشيها بالمنقاش.", "Divide into balls, fill with turkish delight or dates, and decorate with tweezers."),
   S("اخبزيها على 180 درجة حتى يصبح أسفلها ذهبيًا والوجه فاتحًا.", "Bake at 180°C until golden underneath and pale on top.", 18),
   S("اتركيها تبرد ثم رشّي عليها السكر البودرة بكثرة.", "Let cool, then dust generously with icing sugar.")])

R("ghorayeba-nuts-ballah", "oriental", "roll", "بلح الشام", "Balah el Sham", 45, 8, 2,
  [(1, "cup", "ماء", "water"), (60, "g", "زبدة", "butter"), (1, "cup", "دقيق", "flour"), (3, "pc", "بيض", "eggs"), (1, "tsp", "فانيليا", "vanilla"),
   (null, "pc", "زيت للقلي", "oil for frying"), (1.5, "cup", "قطر بارد", "cold syrup")],
  [S("اغلي الماء مع الزبدة، وأضيفي الدقيق دفعة واحدة وحرّكي حتى تتجمع العجينة.", "Boil the water with the butter, add the flour all at once and stir until it forms a ball.", 2),
   S("اتركيها تبرد قليلًا، ثم أضيفي البيض واحدة واحدة مع الخفق حتى تلمع.", "Cool slightly, then beat in the eggs one at a time until glossy."),
   S("ضعيها في كيس حلواني بنزّالة نجمة، واعصري أصابع صغيرة في زيت دافئ وليس ساخنًا.", "Pipe short ridged fingers through a star nozzle into warm, not hot, oil."),
   S("ارفعي الحرارة تدريجيًا حتى تحمرّ وتنتفخ، ثم اغمسيها في القطر البارد.", "Raise the heat slowly until they puff and turn golden, then dip in cold syrup.", 8)])

R("katayef-cream-baked", "oriental", "kunafa", "كنافة الصينية بالمانجو", "Mango Kunafa Tray", 50, 8, 2,
  [(400, "g", "عجينة كنافة", "kunafa dough"), (150, "g", "زبدة مذابة", "melted butter"), (2, "cup", "قشطة أو مهلبية سميكة", "ashta or thick custard"),
   (2, "pc", "مانجو مقطعة", "mangoes, diced"), (1, "cup", "قطر بارد", "cold syrup")],
  [S("اخلطي العجينة مع الزبدة واضغطيها في صينية، واخبزيها على 180 درجة حتى تحمرّ.", "Mix the dough with the butter, press into a tray and bake at 180°C until golden.", 30),
   S("اسكبي القطر البارد واتركيها تبرد.", "Pour over the cold syrup and let cool."),
   S("افردي القشطة على الوجه، ثم وزّعي المانجو وبردّيها.", "Spread the cream on top, scatter the mango and chill.", 60)])

R("eish-saraya-quick", "oriental", "cup", "كاسات عيش السرايا", "Aish el Saraya Cups", 20, 6, 1,
  [(8, "pc", "شريحة توست", "toast slices"), (1, "cup", "قطر كراميل", "caramel syrup"), (2, "cup", "مهلبية سميكة", "thick custard"),
   (1, "cup", "كريمة مخفوقة", "whipped cream"), (2, "tbsp", "فستق", "pistachios")],
  [S("حمّصي التوست وقطّعيه مكعبات واغمسيها في قطر الكراميل.", "Toast the bread, dice it and soak it in caramel syrup."),
   S("رصّي في كل كأس طبقة توست ثم مهلبية ثم كريمة.", "Layer bread, custard and cream in each glass."),
   S("زيّنيها بالفستق وقدّميها باردة.", "Top with pistachios and serve cold.")], tags=["quick"])
