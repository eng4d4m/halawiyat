from lib import R, S, null

R("warbat-ashta", "oriental", "tray", "وربات بالقشطة", "Warbat with Ashta", 50, 12, 2,
  [(10, "pc", "ورقة فيلو", "filo sheets"), (120, "g", "زبدة مذابة", "melted butter"), (400, "g", "قشطة سميكة", "thick ashta"), (1, "cup", "قطر بارد", "cold syrup"),
   (2, "tbsp", "فستق ناعم", "ground pistachios")],
  [S("سخّني الفرن على 190 درجة، وقطّعي الفيلو مربعات بعد دهن كل طبقتين بالزبدة.", "Preheat the oven to 190°C; butter the filo in pairs of sheets and cut into squares."),
   S("ضعي ملعقة قشطة على كل مربع واطويه مثلثًا.", "Put a spoon of ashta on each square and fold into a triangle."),
   S("اخبزيها حتى تحمرّ ثم اسكبي القطر البارد، وزيّنيها بالفستق.", "Bake until golden, pour over the cold syrup and sprinkle pistachios.", 20)])

R("namoura-coconut", "oriental", "tray", "نمورة بجوز الهند", "Coconut Namoura", 45, 16, 1,
  [(2, "cup", "سميد", "semolina"), (0.5, "cup", "جوز هند", "coconut"), (0.75, "cup", "سكر", "sugar"), (1, "cup", "حليب", "milk"),
   (0.5, "cup", "زيت", "oil"), (1.5, "tsp", "بيكنج باودر", "baking powder"), (1.5, "cup", "قطر", "syrup")],
  [S("اخلطي كل المكونات ما عدا القطر حتى تحصلي على خليط متجانس.", "Mix everything except the syrup until smooth."),
   S("افرديه في صينية مدهونة وقطّعيه مربعات.", "Spread into a greased tray and score into squares."),
   S("اخبزيه على 180 درجة حتى يحمرّ، ثم اسكبي القطر عليه.", "Bake at 180°C until golden, then pour the syrup over.", 30)])

R("mamoul-nuts", "oriental", "cookie", "معمول بالجوز", "Walnut Maamoul", 70, 30, 2,
  [(3, "cup", "سميد", "semolina"), (1, "cup", "زبدة مذابة", "melted butter"), (0.25, "cup", "ماء ورد", "rose water"), (2, "tbsp", "سكر", "sugar"),
   (2, "cup", "جوز مجروش", "chopped walnuts"), (0.5, "cup", "سكر للحشوة", "sugar for the filling"), (1, "tsp", "قرفة", "cinnamon")],
  [S("افركي السميد بالزبدة واتركيه ليلة كاملة.", "Rub the semolina with the butter and leave overnight."),
   S("أضيفي السكر وماء الورد واعجني بخفة.", "Add the sugar and rose water and knead lightly."),
   S("اخلطي الجوز بالسكر والقرفة، واحشي العجين وشكّليه بالقالب.", "Mix the walnuts with sugar and cinnamon, fill the dough and shape in a mould."),
   S("اخبزيه على 200 درجة حتى يحمرّ أسفله، ورشّي السكر الناعم بعد أن يبرد.", "Bake at 200°C until golden underneath and dust with icing sugar once cool.", 15)])

R("muhallabia-saffron", "oriental", "cup", "مهلبية بالزعفران والهيل", "Saffron Cardamom Pudding", 20, 6, 1,
  [(1, "l", "حليب", "milk"), (0.5, "cup", "نشا", "cornstarch"), (0.75, "cup", "سكر", "sugar"), (0.25, "tsp", "زعفران منقوع", "soaked saffron"),
   (0.5, "tsp", "هيل", "cardamom"), (2, "tbsp", "فستق", "pistachios")],
  [S("ذوّبي النشا في كوب حليب بارد.", "Dissolve the starch in a cup of cold milk."),
   S("سخّني باقي الحليب مع السكر والزعفران والهيل، ثم أضيفي النشا وحرّكي حتى يثقل.", "Heat the rest of the milk with sugar, saffron and cardamom, add the starch and stir until thick.", 8),
   S("وزّعيها في أكواب وبردّيها، ثم زيّنيها بالفستق.", "Pour into cups, chill and top with pistachios.", 120)])

R("katayef-ashta-fried", "oriental", "roll", "قطايف مقلية بالقشطة", "Fried Ashta Qatayef", 40, 6, 2,
  [(18, "pc", "قرص قطايف", "qatayef rounds"), (300, "g", "قشطة سميكة", "thick ashta"), (null, "pc", "زيت للقلي", "oil for frying"), (1, "cup", "قطر بارد", "cold syrup")],
  [S("احشي الأقراص بالقشطة وأغلقيها جيدًا.", "Fill the rounds with ashta and seal well."),
   S("اقليها في زيت متوسط الحرارة حتى تحمرّ.", "Fry in medium-hot oil until golden.", 4),
   S("اغمسيها في القطر البارد مباشرة.", "Dip straight into cold syrup.")])

R("dates-tahini-halawa", "oriental", "cup", "تمر بالطحينة والسمسم", "Dates with Tahini", 10, 4, 1,
  [(16, "pc", "تمر مجدول", "medjool dates"), (4, "tbsp", "طحينة", "tahini"), (1, "tbsp", "سمسم محمص", "toasted sesame"), (8, "pc", "جوز", "walnut halves")],
  [S("انزعي نوى التمر، وضعي نصف جوزة مكانها.", "Pit the dates and put half a walnut inside each."),
   S("رصّيها في طبق واسكبي الطحينة فوقها.", "Arrange on a plate and drizzle with tahini."),
   S("رشّي السمسم وقدّميها.", "Sprinkle with sesame and serve.")], tags=["healthy"])

R("basbousa-nutella", "oriental", "tray", "بسبوسة بالنوتيلا", "Nutella Basbousa", 45, 12, 1,
  [(2, "cup", "سميد", "semolina"), (0.75, "cup", "سكر", "sugar"), (1, "cup", "زبادي", "yogurt"), (0.5, "cup", "زبدة مذابة", "melted butter"),
   (1, "tsp", "بيكنج باودر", "baking powder"), (0.5, "cup", "نوتيلا", "Nutella"), (1, "cup", "قطر", "syrup")],
  [S("اخلطي السميد والسكر والبيكنج باودر مع الزبادي والزبدة.", "Mix semolina, sugar and baking powder with yogurt and butter."),
   S("افردي نصف الخليط، ثم طبقة نوتيلا، ثم باقي الخليط.", "Spread half the mixture, then a layer of Nutella, then the rest."),
   S("اخبزيها على 180 درجة حتى تحمرّ، ثم اسكبي القطر.", "Bake at 180°C until golden, then pour over the syrup.", 30)])

R("sheer-khurma", "oriental", "cup", "شعيرية بالحليب والتمر", "Vermicelli Milk with Dates", 25, 6, 1,
  [(1, "cup", "شعيرية", "vermicelli"), (2, "tbsp", "سمن", "ghee"), (1, "l", "حليب", "milk"), (0.33, "cup", "سكر", "sugar"),
   (8, "pc", "تمر مقطع", "chopped dates"), (0.5, "tsp", "هيل", "cardamom"), (0.25, "cup", "مكسرات", "nuts")],
  [S("حمّصي الشعيرية في السمن حتى تحمرّ.", "Toast the vermicelli in ghee until golden.", 4),
   S("أضيفي الحليب والسكر والهيل واتركيها تغلي على نار هادئة حتى تنضج.", "Add the milk, sugar and cardamom and simmer until soft.", 12),
   S("أضيفي التمر والمكسرات، وقدّميها ساخنة أو باردة.", "Stir in the dates and nuts and serve warm or cold.")])

R("riz-asfar", "oriental", "cup", "أرز بالزعفران الحلو", "Sweet Saffron Rice (Zerde)", 45, 6, 1,
  [(1, "cup", "أرز", "rice"), (5, "cup", "ماء", "water"), (1, "cup", "سكر", "sugar"), (0.5, "tsp", "زعفران", "saffron"),
   (2, "tbsp", "نشا", "cornstarch"), (1, "tbsp", "ماء ورد", "rose water"), (2, "tbsp", "صنوبر وزبيب", "pine nuts and raisins")],
  [S("اسلقي الأرز في الماء حتى يلين تمامًا.", "Simmer the rice in the water until very soft.", 25),
   S("أضيفي السكر والزعفران والنشا المذاب، وحرّكي حتى يثقل.", "Add the sugar, saffron and dissolved starch and stir until thick.", 8),
   S("أضيفي ماء الورد ووزّعيه في أطباق، وزيّنيه بالصنوبر والزبيب.", "Add the rose water, pour into bowls and top with pine nuts and raisins.")])

R("ghoraiba-sesame-barazek", "oriental", "cookie", "برازق", "Barazek (Sesame Cookies)", 45, 30, 2,
  [(2, "cup", "دقيق", "flour"), (150, "g", "زبدة", "butter"), (0.75, "cup", "سكر", "sugar"), (1, "pc", "بيضة", "egg"), (1, "tsp", "بيكنج باودر", "baking powder"),
   (1, "cup", "سمسم", "sesame"), (2, "tbsp", "عسل", "honey"), (0.5, "cup", "فستق مجروش", "chopped pistachios")],
  [S("اخفقي الزبدة والسكر والبيضة، ثم أضيفي الدقيق والبيكنج باودر.", "Beat the butter, sugar and egg, then add the flour and baking powder."),
   S("اخلطي السمسم مع العسل، وجهّزي الفستق في طبق آخر.", "Mix the sesame with the honey, and put the pistachios on another plate."),
   S("افردي كرات العجين أقراصًا رقيقة، واضغطي وجهًا في السمسم والآخر في الفستق.", "Flatten balls of dough into thin discs; press one side in sesame and the other in pistachios."),
   S("اخبزيها على 170 درجة حتى يحمرّ السمسم.", "Bake at 170°C until the sesame is golden.", 15)])

R("halawa-cheese-quick", "oriental", "cup", "كاسات الكنافة بالمهلبية", "Kunafa Custard Cups", 30, 6, 1,
  [(200, "g", "عجينة كنافة", "kunafa dough"), (80, "g", "زبدة", "butter"), (2, "cup", "مهلبية", "milk pudding"), (0.5, "cup", "قطر", "syrup"),
   (2, "tbsp", "فستق", "pistachios")],
  [S("حمّصي الكنافة المقطعة في الزبدة على النار حتى تصبح ذهبية ومقرمشة.", "Toast the chopped kunafa in the butter in a pan until golden and crisp.", 10),
   S("أضيفي القطر وقلّبي، ثم اتركيها تبرد.", "Stir in the syrup and let it cool."),
   S("رصّي في الكاسات طبقات من المهلبية والكنافة، وزيّنيها بالفستق.", "Layer pudding and kunafa in glasses and top with pistachios.")])

R("maamoul-mad", "oriental", "tray", "معمول مد بالتمر", "Maamoul Madd (Tray Maamoul)", 60, 16, 2,
  [(3, "cup", "سميد", "semolina"), (1, "cup", "سمن", "ghee"), (0.5, "cup", "حليب", "milk"), (1, "tsp", "خميرة", "yeast"),
   (500, "g", "عجوة", "date paste"), (2, "tbsp", "سمن للعجوة", "ghee for the dates")],
  [S("افركي السميد بالسمن واتركيه يرتاح، ثم أضيفي الحليب والخميرة واعجني.", "Rub the semolina with ghee and rest it, then add the milk and yeast and knead."),
   S("اعجني العجوة مع السمن حتى تلين.", "Knead the dates with ghee until soft."),
   S("افردي نصف العجين في صينية، ثم العجوة، ثم باقي العجين.", "Press half the dough into a tray, then the dates, then the rest of the dough."),
   S("قطّعيها مربعات واخبزيها على 180 درجة حتى تحمرّ.", "Cut into squares and bake at 180°C until golden.", 35)])

R("ladyfingers-zainab", "oriental", "roll", "أصابع زينب", "Zainab's Fingers", 60, 30, 2,
  [(2, "cup", "دقيق", "flour"), (0.5, "cup", "سميد", "semolina"), (0.5, "cup", "زيت", "oil"), (0.75, "cup", "عصير برتقال", "orange juice"),
   (1, "tsp", "بيكنج باودر", "baking powder"), (null, "pc", "زيت للقلي", "oil for frying"), (1.5, "cup", "قطر", "syrup")],
  [S("اخلطي الدقيق والسميد والبيكنج باودر مع الزيت، ثم أضيفي العصير حتى تتماسك عجينة طرية.", "Mix the flour, semolina and baking powder with the oil, then add juice to make a soft dough."),
   S("شكّليها أصابع صغيرة واضغطيها على مصفاة لتأخذ شكل الخطوط.", "Shape into small fingers and roll them on a sieve to mark ridges."),
   S("اقليها على نار هادئة حتى تحمرّ.", "Fry over low heat until golden.", 6),
   S("اغمسيها في القطر وقدّميها.", "Dip in syrup and serve.")])

R("kunafa-nutella-rolls", "oriental", "roll", "أصابع الكنافة بالنوتيلا", "Nutella Kunafa Rolls", 45, 12, 2,
  [(300, "g", "عجينة كنافة طويلة", "long kunafa strands"), (100, "g", "زبدة مذابة", "melted butter"), (1, "cup", "نوتيلا", "Nutella"), (0.5, "cup", "قطر", "syrup")],
  [S("افردي خصلات من الكنافة مدهونة بالزبدة.", "Lay out buttered bundles of kunafa strands."),
   S("ضعي خطًا من النوتيلا ولفّيها أصابع محكمة.", "Pipe a line of Nutella and roll up tightly."),
   S("اخبزيها على 190 درجة حتى تحمرّ ثم اسكبي القطر.", "Bake at 190°C until golden, then drizzle with syrup.", 25)])

R("qashtouta", "oriental", "cup", "قشطوطة", "Qashtouta", 35, 8, 1,
  [(2, "cup", "بسكويت مطحون", "crushed biscuits"), (80, "g", "زبدة", "butter"), (750, "ml", "حليب", "milk"), (5, "tbsp", "نشا", "cornstarch"),
   (0.5, "cup", "سكر", "sugar"), (200, "ml", "كريمة", "cream"), (0.5, "cup", "صوص كراميل", "caramel sauce")],
  [S("اخلطي البسكويت مع الزبدة واضغطيه في قاع طبق.", "Mix the biscuits with the butter and press into a dish."),
   S("اطهي الحليب والنشا والسكر حتى يثقل، ثم أضيفي الكريمة.", "Cook the milk, starch and sugar until thick, then add the cream.", 8),
   S("اسكبيها على البسكويت وبردّيها، ثم غطّيها بالكراميل.", "Pour over the biscuits, chill, and top with caramel.", 120)])

R("ghoraiba-semolina", "oriental", "cookie", "غريبة السميد", "Semolina Ghoriba", 40, 24, 1,
  [(2, "cup", "سميد ناعم", "fine semolina"), (0.5, "cup", "دقيق", "flour"), (0.75, "cup", "زبدة طرية", "soft butter"), (0.75, "cup", "سكر بودرة", "icing sugar"),
   (1, "tsp", "بيكنج باودر", "baking powder"), (1, "pc", "بيضة", "egg")],
  [S("اخفقي الزبدة والسكر والبيضة، ثم أضيفي السميد والدقيق والبيكنج باودر.", "Beat butter, sugar and egg, then add semolina, flour and baking powder."),
   S("شكّليها كرات واضغطيها قليلًا في السكر البودرة.", "Roll into balls and press lightly into icing sugar."),
   S("اخبزيها على 180 درجة حتى تتشقق.", "Bake at 180°C until cracked on top.", 15)])

R("um-ali-croissant", "oriental", "pie", "أم علي بالكرواسون", "Croissant Om Ali", 25, 6, 1,
  [(6, "pc", "كرواسون", "croissants"), (750, "ml", "حليب", "milk"), (0.33, "cup", "سكر", "sugar"), (0.5, "cup", "مكسرات وزبيب", "nuts and raisins"),
   (100, "ml", "كريمة", "cream")],
  [S("قطّعي الكرواسون ووزّعيه في طبق فرن مع المكسرات.", "Tear the croissants into a baking dish with the nuts."),
   S("سخّني الحليب مع السكر واسكبيه عليه.", "Heat the milk with the sugar and pour it over."),
   S("اسكبي الكريمة على الوجه، وأدخليه الفرن على 220 درجة حتى يحمرّ.", "Pour the cream on top and bake at 220°C until browned.", 12)], tags=["quick"])

R("aseeda-dates", "oriental", "cup", "عصيدة التمر", "Date Aseeda", 25, 4, 1,
  [(1, "cup", "دقيق قمح كامل", "wholewheat flour"), (2, "tbsp", "سمن", "ghee"), (1, "cup", "تمر مهروس", "mashed dates"), (1.5, "cup", "ماء ساخن", "hot water"),
   (0.5, "tsp", "هيل", "cardamom")],
  [S("حمّصي الدقيق في مقلاة جافة حتى يتغير لونه وتفوح رائحته.", "Toast the flour in a dry pan until it darkens and smells nutty.", 8),
   S("ذوّبي التمر في الماء الساخن مع الهيل.", "Dissolve the dates in the hot water with the cardamom."),
   S("أضيفي الدقيق للتمر تدريجيًا مع التحريك حتى يتماسك، ثم أضيفي السمن.", "Stir the flour into the dates gradually until thick, then add the ghee.", 5)])

R("halawa-carrot", "oriental", "cup", "حلوى الجزر بالهيل", "Carrot Halwa", 45, 6, 1,
  [(1, "kg", "جزر مبشور", "grated carrots"), (1, "l", "حليب", "milk"), (0.75, "cup", "سكر", "sugar"), (3, "tbsp", "سمن", "ghee"),
   (0.5, "tsp", "هيل", "cardamom"), (0.25, "cup", "لوز وفستق", "almonds and pistachios")],
  [S("اطهي الجزر في الحليب على نار متوسطة مع التحريك حتى يتبخر معظم الحليب.", "Cook the carrots in the milk over medium heat, stirring, until most of the milk evaporates.", 30),
   S("أضيفي السكر والسمن والهيل، وحرّكي حتى يلمع ويتماسك.", "Add the sugar, ghee and cardamom and stir until glossy and thick.", 8),
   S("زيّنيه بالمكسرات وقدّميه دافئًا.", "Top with nuts and serve warm.")])

R("dates-maamoul-balls", "oriental", "ball", "كرات المعمول السريعة", "Quick Maamoul Bites", 20, 20, 1,
  [(300, "g", "عجوة", "date paste"), (1, "cup", "بسكويت شاي مطحون", "ground tea biscuits"), (2, "tbsp", "زبدة", "butter"), (0.5, "tsp", "هيل", "cardamom"),
   (0.5, "cup", "جوز هند", "coconut")],
  [S("اعجني العجوة مع البسكويت والزبدة والهيل.", "Knead the date paste with the biscuits, butter and cardamom."),
   S("شكّليها كرات ودحرجيها في جوز الهند.", "Roll into balls and coat in coconut."),
   S("بردّيها قليلًا قبل التقديم.", "Chill briefly before serving.", 20)])

R("ghraybeh-chocolate", "oriental", "cookie", "غريبة بالكاكاو", "Cocoa Ghraybeh", 35, 24, 1,
  [(1, "cup", "زبدة طرية", "soft butter"), (1, "cup", "سكر بودرة", "icing sugar"), (2, "cup", "دقيق", "flour"), (0.33, "cup", "كاكاو", "cocoa")],
  [S("اخفقي الزبدة والسكر حتى يصبح كريميًا.", "Beat the butter and sugar until creamy."),
   S("أضيفي الدقيق والكاكاو حتى تتماسك عجينة ناعمة.", "Add the flour and cocoa to make a smooth dough."),
   S("شكّليها كرات واخبزيها على 160 درجة.", "Shape into balls and bake at 160°C.", 15)])

R("muhallabia-pistachio", "oriental", "cup", "مهلبية الفستق", "Pistachio Muhallebi", 20, 6, 1,
  [(1, "l", "حليب", "milk"), (0.5, "cup", "نشا", "cornstarch"), (0.75, "cup", "سكر", "sugar"), (0.5, "cup", "فستق مطحون", "ground pistachios"),
   (1, "tsp", "ماء زهر", "orange blossom water")],
  [S("ذوّبي النشا في قليل من الحليب.", "Dissolve the starch in a little milk."),
   S("سخّني الحليب مع السكر ونصف الفستق، وأضيفي النشا وحرّكي حتى يثقل.", "Heat the milk with sugar and half the pistachios, add the starch and stir until thick.", 8),
   S("أضيفي ماء الزهر، ووزّعيها وزيّنيها بباقي الفستق.", "Add the blossom water, pour out and top with the remaining pistachios.", 90)])

R("kunafa-cups-cheese", "oriental", "kunafa", "كنافة بالجبن في القوالب الصغيرة", "Mini Cheese Kunafa", 40, 12, 2,
  [(300, "g", "عجينة كنافة", "kunafa dough"), (120, "g", "زبدة مذابة", "melted butter"), (300, "g", "موزاريلا", "mozzarella"), (1, "cup", "قطر", "syrup")],
  [S("اخلطي الكنافة بالزبدة، واضغطي طبقة في قوالب الكب كيك.", "Mix the kunafa with butter and press a layer into muffin tins."),
   S("ضعي الجبنة في الوسط وغطّيها بالكنافة.", "Add cheese in the middle and cover with more kunafa."),
   S("اخبزيها على 200 درجة حتى تحمرّ، واسكبي القطر وقدّميها ساخنة.", "Bake at 200°C until golden, drizzle with syrup and serve hot.", 20)])

R("lokma-turkish", "oriental", "ball", "لقمة تركية", "Turkish Lokma", 60, 8, 2,
  [(2, "cup", "دقيق", "flour"), (1, "tbsp", "خميرة", "yeast"), (1, "tbsp", "سكر", "sugar"), (1.5, "cup", "ماء دافئ", "warm water"),
   (null, "pc", "زيت للقلي", "oil for frying"), (1.5, "cup", "قطر بالليمون", "lemon syrup"), (1, "tsp", "قرفة", "cinnamon")],
  [S("اخلطي المكونات حتى تصبح عجينة لزجة، واتركيها تتخمر.", "Mix into a sticky batter and leave to rise.", 40),
   S("اقلي ملاعق صغيرة منها حتى تحمرّ.", "Fry small spoonfuls until golden.", 5),
   S("اغمسيها في القطر ورشّي القرفة.", "Dip in syrup and sprinkle with cinnamon.")])

R("halva-tahini-bars", "oriental", "tray", "حلاوة طحينية منزلية", "Homemade Tahini Halva", 20, 12, 2,
  [(1, "cup", "طحينة", "tahini"), (1, "cup", "سكر", "sugar"), (0.33, "cup", "ماء", "water"), (0.5, "cup", "فستق", "pistachios"),
   (1, "tsp", "فانيليا", "vanilla")],
  [S("اغلي السكر مع الماء حتى يصل لمرحلة الخيط القوي (حوالي 118 درجة).", "Boil the sugar and water to the firm-ball stage (about 118°C).", 8),
   S("سخّني الطحينة قليلًا وأضيفي الفانيليا والفستق.", "Warm the tahini slightly and add the vanilla and pistachios."),
   S("اسكبي القطر على الطحينة وحرّكي بسرعة حتى يتكتل، ثم اضغطيها في قالب.", "Pour the syrup into the tahini and stir fast until it seizes, then press into a tin."),
   S("اتركيها تبرد تمامًا قبل التقطيع.", "Let it cool completely before slicing.", 60)])
