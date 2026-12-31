from lib import R, S, null

R("panna-cotta", "cold", "cup", "بانا كوتا بصوص الفراولة", "Panna Cotta with Strawberry Sauce", 20, 6, 2,
  [(500, "ml", "كريمة طبخ", "cream"), (250, "ml", "حليب", "milk"), (0.5, "cup", "سكر", "sugar"), (1, "tbsp", "جيلاتين بودرة", "powdered gelatine"),
   (3, "tbsp", "ماء بارد", "cold water"), (1, "tsp", "فانيليا", "vanilla"), (250, "g", "فراولة", "strawberries"), (2, "tbsp", "سكر للصوص", "sugar for the sauce")],
  [S("انقعي الجيلاتين في الماء البارد حتى ينتفخ.", "Bloom the gelatine in the cold water.", 5),
   S("سخّني الكريمة والحليب والسكر دون غليان، ثم أذيبي الجيلاتين وأضيفي الفانيليا.", "Heat the cream, milk and sugar without boiling, then dissolve the gelatine and add vanilla."),
   S("وزّعيها في أكواب وبردّيها حتى تتماسك.", "Pour into cups and chill until set.", 240),
   S("اطهي الفراولة مع السكر حتى تلين، واسكبيها على الوجه.", "Cook the strawberries with sugar until soft and spoon over the top.", 5)])

R("creme-caramel", "cold", "cup", "كريم كراميل", "Crème Caramel", 70, 6, 2,
  [(0.75, "cup", "سكر للكراميل", "sugar for caramel"), (4, "pc", "بيض", "eggs"), (2, "pc", "صفار بيض", "egg yolks"), (500, "ml", "حليب", "milk"), (0.5, "cup", "سكر", "sugar"),
   (1, "tsp", "فانيليا", "vanilla")],
  [S("ذوّبي سكر الكراميل في مقلاة حتى يصبح ذهبيًا داكنًا، واسكبيه في القوالب.", "Melt the caramel sugar until deep amber and pour into the moulds.", 8),
   S("اخفقي البيض والصفار والسكر بهدوء، ثم أضيفي الحليب الدافئ والفانيليا.", "Gently whisk the eggs, yolks and sugar, then add the warm milk and vanilla."),
   S("صفّي الخليط فوق الكراميل.", "Strain the custard over the caramel."),
   S("اخبزيه في حمام مائي على 160 درجة حتى يثبت.", "Bake in a water bath at 160°C until set.", 40),
   S("بردّيه ليلة كاملة ثم اقلبيه.", "Chill overnight, then turn out.")])

R("chocolate-mousse", "cold", "glass", "موس الشوكولاتة", "Chocolate Mousse", 25, 6, 2,
  [(200, "g", "شوكولاتة داكنة", "dark chocolate"), (300, "ml", "كريمة خفق", "whipping cream"), (3, "pc", "بيض مبستر مفصول", "pasteurised eggs, separated"),
   (2, "tbsp", "سكر", "sugar")],
  [S("ذوّبي الشوكولاتة واتركيها تبرد قليلًا، ثم أضيفي الصفار.", "Melt the chocolate, cool slightly and stir in the yolks."),
   S("اخفقي الكريمة حتى قمم طرية.", "Whip the cream to soft peaks."),
   S("اخفقي البياض مع السكر حتى يتماسك.", "Whisk the whites with the sugar until stiff."),
   S("قلّبي الكريمة ثم البياض في الشوكولاتة بلطف، ووزّعيها في كاسات.", "Fold the cream, then the whites, into the chocolate and spoon into glasses."),
   S("بردّيها حتى تتماسك.", "Chill until set.", 180)])

R("mango-mousse", "cold", "glass", "موس المانجو", "Mango Mousse", 20, 6, 1,
  [(2, "cup", "مانجو مهروس", "mango purée"), (300, "ml", "كريمة خفق", "whipping cream"), (0.25, "cup", "سكر", "sugar"), (2, "tsp", "جيلاتين", "gelatine"),
   (3, "tbsp", "ماء", "water")],
  [S("انقعي الجيلاتين في الماء ثم أذيبيه بالتسخين الخفيف.", "Bloom the gelatine in the water, then melt it gently."),
   S("اخلطيه مع المانجو والسكر.", "Mix it into the mango with the sugar."),
   S("اخفقي الكريمة وقلّبيها مع المانجو، ووزّعيها في كاسات.", "Whip the cream, fold into the mango and spoon into glasses."),
   S("بردّيها حتى تتماسك.", "Chill until set.", 180)])

R("trifle", "cold", "glass", "ترايفل", "Trifle", 40, 8, 1,
  [(1, "pc", "كيكة إسفنجية مقطعة", "sponge cake, cubed"), (1, "pack", "جيلي فراولة محضّر", "strawberry jelly, set"), (3, "cup", "كاسترد بارد", "cold custard"),
   (2, "cup", "فواكه مشكلة", "mixed fruit"), (1, "cup", "كريمة مخفوقة", "whipped cream")],
  [S("رصّي الكيكة في قاع طبق زجاجي.", "Line a glass bowl with the cake."),
   S("أضيفي الجيلي المقطع والفواكه.", "Add the chopped jelly and fruit."),
   S("اسكبي الكاسترد ثم الكريمة.", "Pour on the custard, then the cream."),
   S("بردّيها ساعتين قبل التقديم.", "Chill for two hours before serving.", 120)])

R("ice-cream-vanilla", "cold", "glass", "آيس كريم الفانيليا بدون آلة", "No-Churn Vanilla Ice Cream", 15, 8, 1,
  [(500, "ml", "كريمة خفق باردة", "cold whipping cream"), (1, "can", "حليب مكثف محلى", "sweetened condensed milk"), (2, "tsp", "فانيليا", "vanilla")],
  [S("اخفقي الكريمة الباردة حتى قمم ثابتة.", "Whip the cold cream to stiff peaks.", 4),
   S("قلّبي الحليب المكثف والفانيليا بلطف.", "Gently fold in the condensed milk and vanilla."),
   S("ضعيه في علبة واتركيه في الفريزر حتى يتجمد.", "Put in a box and freeze until firm.", 360)])

R("ice-cream-chocolate", "cold", "glass", "آيس كريم الشوكولاتة بدون آلة", "No-Churn Chocolate Ice Cream", 15, 8, 1,
  [(500, "ml", "كريمة خفق باردة", "cold whipping cream"), (1, "can", "حليب مكثف محلى", "sweetened condensed milk"), (0.5, "cup", "كاكاو", "cocoa"),
   (100, "g", "شوكولاتة مذابة", "melted chocolate")],
  [S("اخلطي الحليب المكثف مع الكاكاو والشوكولاتة المذابة.", "Mix the condensed milk with the cocoa and melted chocolate."),
   S("اخفقي الكريمة حتى تتماسك وقلّبيها مع الخليط.", "Whip the cream until firm and fold in."),
   S("جمّديه في علبة محكمة.", "Freeze in a sealed box.", 360)])

R("lotus-cheesecake", "cold", "cake", "تشيز كيك اللوتس بارد", "No-Bake Lotus Cheesecake", 30, 10, 1,
  [(250, "g", "بسكويت لوتس", "Lotus biscuits"), (80, "g", "زبدة مذابة", "melted butter"), (400, "g", "جبنة كريمية", "cream cheese"), (300, "ml", "كريمة خفق", "whipping cream"),
   (0.5, "cup", "سكر بودرة", "icing sugar"), (1, "cup", "زبدة لوتس", "Lotus spread")],
  [S("اطحني البسكويت واخلطيه بالزبدة واضغطيه في قالب.", "Crush the biscuits, mix with butter and press into a tin."),
   S("اخفقي الجبنة والسكر ونصف زبدة اللوتس، ثم أضيفي الكريمة المخفوقة.", "Beat the cream cheese, sugar and half the Lotus spread, then fold in the whipped cream."),
   S("افرديها على القاعدة وبردّيها.", "Spread over the base and chill.", 240),
   S("ذوّبي باقي زبدة اللوتس قليلًا واسكبيها على الوجه.", "Warm the rest of the spread slightly and pour over the top.")])

R("mahalabia-biscuit-cake", "cold", "tray", "كيكة البسكويت بالشوكولاتة", "Chocolate Biscuit Fridge Cake", 25, 10, 1,
  [(400, "g", "بسكويت شاي", "tea biscuits"), (1, "l", "حليب", "milk"), (5, "tbsp", "نشا", "cornstarch"), (4, "tbsp", "كاكاو", "cocoa"), (0.75, "cup", "سكر", "sugar"),
   (2, "tbsp", "زبدة", "butter")],
  [S("اطهي الحليب مع النشا والكاكاو والسكر حتى يثقل، ثم أضيفي الزبدة.", "Cook the milk with the starch, cocoa and sugar until thick, then add the butter.", 8),
   S("رصّي طبقة بسكويت مغموس بالحليب في صينية، ثم طبقة كريمة.", "Lay milk-dipped biscuits in a tray, then a layer of cream."),
   S("كرّري الطبقات وانتهي بالكريمة.", "Repeat the layers, finishing with cream."),
   S("بردّيها 4 ساعات.", "Chill for 4 hours.", 240)])

R("chia-pudding", "cold", "glass", "بودنج الشيا", "Chia Pudding", 5, 2, 1,
  [(4, "tbsp", "بذور شيا", "chia seeds"), (1, "cup", "حليب", "milk"), (1, "tbsp", "عسل", "honey"), (0.5, "tsp", "فانيليا", "vanilla"), (0.5, "cup", "فواكه", "fruit")],
  [S("اخلطي الشيا مع الحليب والعسل والفانيليا، وقلّبي مرة بعد 5 دقائق.", "Mix the chia with milk, honey and vanilla; stir again after 5 minutes.", 5),
   S("اتركيها في الثلاجة ليلة كاملة.", "Leave in the fridge overnight."),
   S("قدّميها مع الفواكه.", "Serve topped with fruit.")], tags=["healthy"])

R("fruit-salad-cream", "cold", "glass", "سلطة فواكه بالكريمة", "Fruit Salad with Cream", 15, 6, 1,
  [(4, "cup", "فواكه مقطعة", "chopped fruit"), (1, "cup", "كريمة مخفوقة", "whipped cream"), (2, "tbsp", "عسل", "honey"), (1, "tbsp", "عصير ليمون", "lemon juice")],
  [S("اخلطي الفواكه مع الليمون والعسل.", "Toss the fruit with lemon and honey."),
   S("وزّعيها في كاسات وضعي الكريمة على الوجه.", "Divide into glasses and top with cream.")], tags=["healthy"])

R("frozen-yogurt-bark", "cold", "tray", "زبادي مجمد بالتوت", "Frozen Yogurt Berry Bark", 10, 8, 1,
  [(2, "cup", "زبادي يوناني", "Greek yogurt"), (2, "tbsp", "عسل", "honey"), (1, "cup", "توت مشكل", "mixed berries"), (2, "tbsp", "مكسرات", "nuts")],
  [S("اخلطي الزبادي بالعسل وافرديه على صينية مبطنة.", "Mix the yogurt with honey and spread on a lined tray."),
   S("وزّعي التوت والمكسرات.", "Scatter over the berries and nuts."),
   S("جمّديه ثم كسّريه قطعًا.", "Freeze, then break into pieces.", 180)], tags=["healthy"])

R("semifreddo-coffee", "cold", "cake", "سميفريدو القهوة", "Coffee Semifreddo", 25, 8, 2,
  [(4, "pc", "صفار بيض", "egg yolks"), (0.5, "cup", "سكر", "sugar"), (2, "tbsp", "قهوة مذابة", "dissolved coffee"), (400, "ml", "كريمة خفق", "whipping cream")],
  [S("اخفقي الصفار والسكر فوق حمام مائي حتى يثقل ويسخن.", "Whisk the yolks and sugar over a water bath until thick and hot.", 6),
   S("أضيفي القهوة واتركيه يبرد.", "Add the coffee and let it cool."),
   S("اخفقي الكريمة وقلّبيها في الخليط، واسكبيه في قالب مبطن.", "Whip the cream, fold it in and pour into a lined tin."),
   S("جمّديه ثم قطّعيه شرائح.", "Freeze, then slice.", 360)])

R("jelly-cups", "cold", "glass", "كاسات الجيلي بالكريمة", "Jelly and Cream Cups", 15, 6, 1,
  [(2, "pack", "جيلي بنكهتين", "jelly in two flavours"), (2, "cup", "ماء مغلي", "boiling water"), (2, "cup", "ماء بارد", "cold water"), (1, "cup", "كريمة مخفوقة", "whipped cream")],
  [S("حضّري النكهة الأولى، واسكبيها في كاسات مائلة وبردّيها.", "Make the first flavour, pour into tilted glasses and chill.", 90),
   S("حضّري الثانية واسكبيها والكاسات مستقيمة.", "Make the second and pour it with the glasses upright.", 90),
   S("زيّنيها بالكريمة.", "Top with cream.")])

R("magnolia-banana", "cold", "glass", "بودنج الموز على طريقة ماجنوليا", "Banana Pudding (Magnolia Style)", 25, 8, 1,
  [(1, "can", "حليب مكثف", "condensed milk"), (1.5, "cup", "حليب بارد", "cold milk"), (1, "pack", "بودنج فانيليا سريع", "instant vanilla pudding"),
   (500, "ml", "كريمة خفق", "whipping cream"), (4, "pc", "موز", "bananas"), (200, "g", "بسكويت فانيليا", "vanilla wafers")],
  [S("اخفقي الحليب المكثف والحليب والبودنج دقيقتين، وبردّيه.", "Whisk the condensed milk, milk and pudding mix for two minutes and chill.", 10),
   S("اخفقي الكريمة وقلّبيها في البودنج.", "Whip the cream and fold into the pudding."),
   S("رصّي طبقات من البسكويت والموز والبودنج.", "Layer wafers, banana and pudding."),
   S("بردّيه 4 ساعات.", "Chill for 4 hours.", 240)])

R("affogato", "cold", "cup", "أفوجاتو", "Affogato", 5, 1, 1,
  [(2, "pc", "كرة آيس كريم فانيليا", "scoops vanilla ice cream"), (1, "pc", "شوت إسبريسو ساخن", "hot espresso shot")],
  [S("ضعي الآيس كريم في كوب صغير.", "Put the ice cream in a small glass."),
   S("اسكبي الإسبريسو الساخن عليه وقدّميه فورًا.", "Pour over the hot espresso and serve at once.")])

R("eton-mess", "cold", "glass", "إيتون ميس", "Eton Mess", 15, 4, 1,
  [(300, "ml", "كريمة خفق", "whipping cream"), (8, "pc", "مرينغ صغير", "small meringues"), (300, "g", "فراولة", "strawberries"), (1, "tbsp", "سكر", "sugar")],
  [S("قطّعي الفراولة واخلطي نصفها بالسكر.", "Chop the strawberries and toss half with sugar."),
   S("اخفقي الكريمة حتى قمم طرية.", "Whip the cream to soft peaks."),
   S("كسّري المرينغ وقلّبيه مع الكريمة والفراولة، وقدّميه فورًا.", "Break in the meringues, fold through the cream and strawberries, and serve right away.")], tags=["quick"])

R("kulfi", "cold", "glass", "كولفي بالهيل والفستق", "Pistachio Cardamom Kulfi", 30, 8, 1,
  [(1, "can", "حليب مبخر", "evaporated milk"), (1, "can", "حليب مكثف", "condensed milk"), (200, "ml", "كريمة", "cream"), (1, "tsp", "هيل", "cardamom"),
   (0.5, "cup", "فستق مجروش", "chopped pistachios")],
  [S("اخلطي الحليب والكريمة والهيل على نار هادئة دقائق.", "Warm the milks, cream and cardamom gently for a few minutes.", 5),
   S("أضيفي الفستق واتركيه يبرد.", "Add the pistachios and let cool."),
   S("اسكبيه في قوالب وجمّديه.", "Pour into moulds and freeze.", 360)])

R("granita-lemon", "cold", "glass", "جرانيتا الليمون", "Lemon Granita", 15, 6, 1,
  [(3, "cup", "ماء", "water"), (0.75, "cup", "سكر", "sugar"), (0.75, "cup", "عصير ليمون", "lemon juice"), (1, "tbsp", "نعناع", "mint")],
  [S("ذوّبي السكر في الماء الدافئ، وأضيفي الليمون.", "Dissolve the sugar in warm water and add the lemon juice."),
   S("اسكبيه في صينية في الفريزر، واكشطيه بالشوكة كل 30 دقيقة.", "Freeze in a tray, scraping with a fork every 30 minutes.", 180),
   S("قدّميه في كاسات مع النعناع.", "Serve in glasses with mint.")])

R("watermelon-sorbet", "cold", "glass", "سوربيه البطيخ", "Watermelon Sorbet", 10, 6, 1,
  [(4, "cup", "بطيخ منزوع البذر ومجمد", "frozen seedless watermelon"), (2, "tbsp", "عسل", "honey"), (1, "tbsp", "عصير ليمون", "lemon juice")],
  [S("اخلطي البطيخ المجمد مع العسل والليمون في الخلاط حتى ينعم.", "Blend the frozen watermelon with honey and lemon until smooth."),
   S("قدّميه فورًا أو جمّديه ساعة ليتماسك أكثر.", "Serve at once, or freeze an hour for a firmer scoop.", 60)], tags=["healthy"])

R("mango-lassi-pops", "cold", "glass", "مصاصات المانجو بالزبادي", "Mango Yogurt Pops", 10, 8, 1,
  [(2, "cup", "مانجو", "mango"), (1, "cup", "زبادي", "yogurt"), (2, "tbsp", "عسل", "honey")],
  [S("اخلطي كل المكونات في الخلاط.", "Blend everything together."),
   S("اسكبيها في قوالب المصاصات وجمّديها.", "Pour into ice-pop moulds and freeze.", 300)], tags=["healthy"])

R("oreo-dessert-cups", "cold", "glass", "كاسات الأوريو", "Oreo Dessert Cups", 15, 6, 1,
  [(16, "pc", "بسكويت أوريو", "Oreo cookies"), (250, "g", "جبنة كريمية", "cream cheese"), (300, "ml", "كريمة خفق", "whipping cream"), (0.33, "cup", "سكر بودرة", "icing sugar")],
  [S("اطحني الأوريو خشنًا.", "Crush the Oreos coarsely."),
   S("اخفقي الجبنة والسكر، ثم أضيفي الكريمة المخفوقة.", "Beat the cream cheese and sugar, then fold in the whipped cream."),
   S("رصّي طبقات من الأوريو والكريمة في الكاسات وبردّيها.", "Layer Oreo crumbs and cream in glasses and chill.", 60)], tags=["quick"])

R("cold-cheesecake-cups-berry", "cold", "glass", "كاسات تشيز كيك التوت", "Berry Cheesecake Cups", 15, 6, 1,
  [(150, "g", "بسكويت دايجستف", "digestive biscuits"), (40, "g", "زبدة", "butter"), (300, "g", "جبنة كريمية", "cream cheese"), (200, "ml", "كريمة خفق", "whipping cream"),
   (0.33, "cup", "سكر بودرة", "icing sugar"), (1, "cup", "صوص توت", "berry sauce")],
  [S("اخلطي البسكويت المطحون بالزبدة ووزّعيه في الكاسات.", "Mix the crushed biscuits with butter and divide among glasses."),
   S("اخفقي الجبنة والسكر والكريمة، ووزّعيها.", "Beat the cream cheese, sugar and cream, and spoon on top."),
   S("أضيفي صوص التوت وبردّيها.", "Add the berry sauce and chill.", 60)], tags=["quick"])

R("milk-jelly-rose", "cold", "glass", "جيلي الحليب بالورد", "Rose Milk Jelly", 15, 6, 1,
  [(750, "ml", "حليب", "milk"), (0.5, "cup", "سكر", "sugar"), (1.5, "tbsp", "جيلاتين", "gelatine"), (4, "tbsp", "ماء", "water"), (2, "tsp", "ماء ورد", "rose water")],
  [S("انقعي الجيلاتين في الماء.", "Bloom the gelatine in the water.", 5),
   S("سخّني الحليب والسكر، ثم أذيبي الجيلاتين وأضيفي ماء الورد.", "Warm the milk and sugar, dissolve the gelatine and add the rose water."),
   S("اسكبيه في قوالب وبردّيه.", "Pour into moulds and chill.", 240)])

R("tapioca-coconut", "cold", "glass", "بودنج التابيوكا بجوز الهند", "Coconut Tapioca Pudding", 30, 4, 1,
  [(0.5, "cup", "لؤلؤ تابيوكا صغير", "small tapioca pearls"), (1, "can", "حليب جوز هند", "coconut milk"), (1, "cup", "حليب", "milk"), (0.33, "cup", "سكر", "sugar"),
   (1, "cup", "مانجو مقطعة", "diced mango")],
  [S("انقعي التابيوكا في الماء 20 دقيقة.", "Soak the tapioca in water for 20 minutes.", 20),
   S("اطهيها مع الحليبين والسكر على نار هادئة مع التحريك حتى تصبح شفافة.", "Simmer with both milks and sugar, stirring, until the pearls turn clear.", 15),
   S("بردّيها وقدّميها مع المانجو.", "Chill and serve with mango.", 120)])

R("frozen-banana-bites", "cold", "ball", "قطع الموز المجمد بالشوكولاتة", "Frozen Chocolate Banana Bites", 15, 4, 1,
  [(3, "pc", "موز", "bananas"), (100, "g", "شوكولاتة داكنة", "dark chocolate"), (2, "tbsp", "زبدة فول سوداني", "peanut butter"), (2, "tbsp", "مكسرات مجروشة", "chopped nuts")],
  [S("قطّعي الموز شرائح سميكة، وضعي القليل من زبدة الفول بين كل شريحتين.", "Slice the bananas thickly and sandwich pairs with peanut butter."),
   S("اغمسيها في الشوكولاتة المذابة ورشّي المكسرات.", "Dip in melted chocolate and sprinkle with nuts."),
   S("جمّديها حتى تتماسك.", "Freeze until firm.", 60)], tags=["healthy"])

R("pavlova", "cold", "pie", "بافلوفا", "Pavlova", 120, 8, 3,
  [(4, "pc", "بياض بيض", "egg whites"), (1, "cup", "سكر ناعم", "caster sugar"), (1, "tsp", "خل", "vinegar"), (1, "tsp", "نشا", "cornstarch"),
   (300, "ml", "كريمة خفق", "whipping cream"), (2, "cup", "فواكه طازجة", "fresh fruit")],
  [S("اخفقي البياض حتى قمم طرية، ثم أضيفي السكر ملعقة ملعقة حتى يلمع ويثبت.", "Whisk the whites to soft peaks, then add the sugar a spoon at a time until stiff and glossy.", 10),
   S("قلّبي الخل والنشا، وشكّليه دائرة على ورق الخبز.", "Fold in the vinegar and starch and shape into a round on baking paper."),
   S("اخبزيه على 120 درجة، ثم اتركيه يبرد داخل الفرن المطفأ.", "Bake at 120°C, then cool inside the switched-off oven.", 75),
   S("قبل التقديم غطّيه بالكريمة المخفوقة والفواكه.", "Just before serving, top with whipped cream and fruit.")])

R("custard-classic", "cold", "cup", "كاسترد بالفانيليا", "Classic Vanilla Custard", 15, 4, 1,
  [(500, "ml", "حليب", "milk"), (3, "pc", "صفار بيض", "egg yolks"), (0.33, "cup", "سكر", "sugar"), (2, "tbsp", "نشا", "cornstarch"), (1, "tsp", "فانيليا", "vanilla")],
  [S("اخفقي الصفار والسكر والنشا.", "Whisk the yolks, sugar and starch."),
   S("سخّني الحليب واسكبي قليلًا منه على الصفار مع الخفق، ثم أعيديه للقدر.", "Heat the milk, whisk a little into the yolks, then return it all to the pan."),
   S("حرّكي على نار هادئة حتى يثقل، وأضيفي الفانيليا.", "Stir over low heat until thick, then add the vanilla.", 5),
   S("قدّميه دافئًا أو باردًا.", "Serve warm or chilled.")], tags=["quick"])

R("cream-caramel-biscuit", "cold", "cake", "تورتة البسكويت بالكريمة والقهوة", "Coffee Biscuit Icebox Cake", 20, 10, 1,
  [(300, "g", "بسكويت شاي", "tea biscuits"), (1, "cup", "قهوة باردة", "cold coffee"), (500, "ml", "كريمة خفق", "whipping cream"), (0.5, "cup", "سكر بودرة", "icing sugar"),
   (2, "tbsp", "كاكاو", "cocoa")],
  [S("اخفقي الكريمة مع السكر.", "Whip the cream with the sugar."),
   S("اغمسي البسكويت في القهوة ورصّي طبقة في قالب.", "Dip the biscuits in coffee and lay a layer in a tin."),
   S("كرّري طبقات الكريمة والبسكويت.", "Repeat cream and biscuit layers."),
   S("بردّيها ليلة ورشّي الكاكاو.", "Chill overnight and dust with cocoa.")])

R("rice-pudding-mango-cold", "cold", "glass", "كاسات الأرز باللبن بالمانجو", "Mango Rice Pudding Cups", 50, 6, 1,
  [(3, "cup", "أرز باللبن جاهز", "prepared rice pudding"), (1.5, "cup", "مانجو مهروس", "mango purée"), (1, "cup", "مانجو مكعبات", "diced mango")],
  [S("بردّي الأرز باللبن تمامًا.", "Chill the rice pudding completely.", 60),
   S("رصّي طبقات من الأرز والمانجو المهروس في الكاسات.", "Layer the rice pudding and mango purée in glasses."),
   S("زيّنيها بمكعبات المانجو.", "Top with diced mango.")])

R("strawberry-milkshake", "cold", "glass", "ميلك شيك الفراولة", "Strawberry Milkshake", 5, 2, 1,
  [(1.5, "cup", "فراولة", "strawberries"), (2, "pc", "كرة آيس كريم فانيليا", "scoops vanilla ice cream"), (1, "cup", "حليب بارد", "cold milk"), (1, "tbsp", "سكر", "sugar")],
  [S("اخلطي كل المكونات في الخلاط حتى تنعم.", "Blend everything until smooth."),
   S("اسكبيه في كاسات وقدّميه فورًا.", "Pour into glasses and serve at once.")])

R("date-shake", "cold", "glass", "ميلك شيك التمر", "Date Milkshake", 5, 2, 1,
  [(8, "pc", "تمر منزوع النوى", "pitted dates"), (2, "cup", "حليب بارد", "cold milk"), (1, "pc", "موزة", "banana"), (0.5, "tsp", "قرفة", "cinnamon"), (4, "pc", "مكعبات ثلج", "ice cubes")],
  [S("انقعي التمر في قليل من الحليب 5 دقائق ليلين.", "Soak the dates in a little milk for 5 minutes to soften.", 5),
   S("اخلطي كل المكونات حتى ينعم.", "Blend everything until smooth.")], tags=["healthy"])

R("tiramisu-cups", "cold", "glass", "كاسات التيراميسو السريعة", "Quick Tiramisu Cups", 15, 4, 1,
  [(12, "pc", "بسكويت ليدي فينجرز", "ladyfingers"), (0.75, "cup", "قهوة باردة", "cold coffee"), (250, "g", "ماسكاربوني", "mascarpone"), (150, "ml", "كريمة خفق", "whipping cream"),
   (3, "tbsp", "سكر بودرة", "icing sugar"), (1, "tbsp", "كاكاو", "cocoa")],
  [S("اخفقي الماسكاربوني والكريمة والسكر.", "Whisk the mascarpone, cream and sugar."),
   S("كسّري البسكويت المغموس في القهوة في قاع الكاسات.", "Break coffee-dipped ladyfingers into the glasses."),
   S("أضيفي الكريمة وكرّري، ورشّي الكاكاو.", "Add cream, repeat, and dust with cocoa.")], tags=["quick"])

R("halawa-ice-cream", "cold", "glass", "آيس كريم الحلاوة الطحينية", "Halva Ice Cream", 15, 8, 1,
  [(500, "ml", "كريمة خفق", "whipping cream"), (1, "can", "حليب مكثف", "condensed milk"), (200, "g", "حلاوة طحينية مفتتة", "crumbled halva"), (2, "tbsp", "طحينة", "tahini")],
  [S("اخفقي الكريمة حتى تتماسك.", "Whip the cream until firm."),
   S("اخلطي الحليب المكثف مع الطحينة، وقلّبيه مع الكريمة والحلاوة.", "Mix the condensed milk with tahini and fold in with the cream and halva."),
   S("جمّديه.", "Freeze.", 360)])

R("yogurt-parfait", "cold", "glass", "بارفيه الزبادي والجرانولا", "Yogurt Granola Parfait", 5, 2, 1,
  [(1.5, "cup", "زبادي يوناني", "Greek yogurt"), (0.75, "cup", "جرانولا", "granola"), (1, "cup", "توت", "berries"), (1, "tbsp", "عسل", "honey")],
  [S("رصّي في الكاسات طبقات من الزبادي والجرانولا والتوت.", "Layer yogurt, granola and berries in glasses."),
   S("اسكبي العسل على الوجه.", "Drizzle with honey.")], tags=["healthy"])

R("coconut-panna-cotta", "cold", "cup", "بانا كوتا جوز الهند بالمانجو", "Coconut Panna Cotta with Mango", 20, 6, 2,
  [(1, "can", "حليب جوز هند", "coconut milk"), (250, "ml", "كريمة", "cream"), (0.33, "cup", "سكر", "sugar"), (1, "tbsp", "جيلاتين", "gelatine"), (3, "tbsp", "ماء", "water"),
   (1, "cup", "مانجو مهروس", "mango purée")],
  [S("انقعي الجيلاتين في الماء.", "Bloom the gelatine in the water.", 5),
   S("سخّني حليب جوز الهند والكريمة والسكر، وأذيبي الجيلاتين.", "Warm the coconut milk, cream and sugar and dissolve the gelatine."),
   S("وزّعيها في أكواب وبردّيها حتى تتماسك.", "Pour into cups and chill until set.", 240),
   S("اسكبي المانجو على الوجه.", "Spoon the mango over the top.")])

R("chocolate-pudding", "cold", "cup", "بودنج الشوكولاتة", "Chocolate Pudding", 15, 4, 1,
  [(2, "cup", "حليب", "milk"), (0.33, "cup", "سكر", "sugar"), (3, "tbsp", "كاكاو", "cocoa"), (3, "tbsp", "نشا", "cornstarch"), (50, "g", "شوكولاتة", "chocolate"),
   (1, "tsp", "فانيليا", "vanilla")],
  [S("اخفقي السكر والكاكاو والنشا مع قليل من الحليب البارد.", "Whisk the sugar, cocoa and starch with a little cold milk."),
   S("أضيفي باقي الحليب وحرّكي على النار حتى يثقل.", "Add the rest of the milk and stir over heat until thick.", 6),
   S("أضيفي الشوكولاتة والفانيليا، ووزّعيه وبردّيه.", "Stir in the chocolate and vanilla, pour out and chill.", 120)], tags=["quick"])

R("frozen-cheesecake-bites", "cold", "ball", "كرات التشيز كيك المجمدة", "Frozen Cheesecake Bites", 20, 20, 1,
  [(250, "g", "جبنة كريمية", "cream cheese"), (0.33, "cup", "سكر بودرة", "icing sugar"), (1, "tsp", "فانيليا", "vanilla"), (0.75, "cup", "بسكويت مطحون", "biscuit crumbs"),
   (150, "g", "شوكولاتة مذابة", "melted chocolate")],
  [S("اخلطي الجبنة والسكر والفانيليا وبردّيها حتى تتماسك.", "Mix the cream cheese, sugar and vanilla and chill until firm.", 30),
   S("شكّليها كرات ودحرجيها في البسكويت.", "Roll into balls and coat in crumbs."),
   S("اغمسي نصفها في الشوكولاتة وجمّديها.", "Dip halfway in chocolate and freeze.", 60)])

R("muhallabia-orange-cold", "cold", "cup", "مهلبية البرتقال", "Orange Pudding", 15, 6, 1,
  [(3, "cup", "عصير برتقال", "orange juice"), (0.5, "cup", "سكر", "sugar"), (5, "tbsp", "نشا", "cornstarch"), (1, "tbsp", "بشر برتقال", "orange zest")],
  [S("ذوّبي النشا في قليل من العصير البارد.", "Dissolve the starch in a little cold juice."),
   S("سخّني باقي العصير مع السكر والبشر، وأضيفي النشا وحرّكي حتى يثقل ويصبح لامعًا.", "Heat the rest of the juice with sugar and zest, add the starch and stir until thick and glossy.", 5),
   S("وزّعيها في كاسات وبردّيها.", "Pour into glasses and chill.", 120)], tags=["quick"])
