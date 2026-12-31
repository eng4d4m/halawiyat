from lib import R, S, null

def C(id, art, ar, en, time, serves, diff, ing, steps, tags=(), tip=None):
    R(id, "cookies", art, ar, en, time, serves, diff, ing, steps, tags, tip)

C("choc-chip-cookies", "cookie", "كوكيز رقائق الشوكولاتة", "Chocolate Chip Cookies", 30, 24, 1,
  [(115, "g", "زبدة طرية", "soft butter"), (0.5, "cup", "سكر بني", "brown sugar"), (0.25, "cup", "سكر أبيض", "white sugar"), (1, "pc", "بيضة", "egg"), (1, "tsp", "فانيليا", "vanilla"),
   (1.5, "cup", "دقيق", "flour"), (0.5, "tsp", "بيكنج صودا", "baking soda"), (0.5, "tsp", "ملح", "salt"), (1, "cup", "قطع شوكولاتة", "chocolate chips")],
  [S("اخفقي الزبدة والسكرين حتى يصبح كريميًا، ثم البيضة والفانيليا.", "Cream the butter and both sugars, then beat in the egg and vanilla.", 3),
   S("أضيفي الدقيق والصودا والملح، ثم الشوكولاتة.", "Add the flour, soda and salt, then the chocolate chips."),
   S("ضعي كرات على صينية مبطنة بمسافات بينها.", "Scoop balls onto a lined tray, spaced apart."),
   S("اخبزيها على 180 درجة حتى تحمرّ الأطراف ويبقى الوسط طريًا.", "Bake at 180°C until the edges are golden and the centres soft.", 11)],
  tip=("تبريد العجينة ساعة يعطي كوكيز أسمك وأطيب.", "Chilling the dough for an hour gives thicker, tastier cookies."))

C("oat-raisin-cookies", "cookie", "كوكيز الشوفان والزبيب", "Oatmeal Raisin Cookies", 30, 20, 1,
  [(115, "g", "زبدة", "butter"), (0.75, "cup", "سكر بني", "brown sugar"), (1, "pc", "بيضة", "egg"), (1, "cup", "دقيق", "flour"), (1.5, "cup", "شوفان", "oats"),
   (1, "tsp", "قرفة", "cinnamon"), (0.5, "tsp", "بيكنج صودا", "baking soda"), (0.75, "cup", "زبيب", "raisins")],
  [S("اخفقي الزبدة والسكر والبيضة.", "Cream the butter, sugar and egg."),
   S("أضيفي الدقيق والشوفان والقرفة والصودا والزبيب.", "Stir in the flour, oats, cinnamon, soda and raisins."),
   S("اخبزي كرات منها على 180 درجة.", "Bake spoonfuls at 180°C.", 12)])

C("butter-cookies", "cookie", "بسكويت الزبدة", "Butter Cookies", 35, 30, 1,
  [(200, "g", "زبدة طرية", "soft butter"), (0.75, "cup", "سكر بودرة", "icing sugar"), (1, "pc", "بيضة", "egg"), (1, "tsp", "فانيليا", "vanilla"), (2.25, "cup", "دقيق", "flour")],
  [S("اخفقي الزبدة والسكر حتى يبيض، ثم البيضة والفانيليا.", "Beat the butter and sugar until pale, then the egg and vanilla.", 4),
   S("أضيفي الدقيق حتى تصبح عجينة طرية.", "Add the flour to make a soft dough."),
   S("اعصريها بكيس حلواني ونزّالة نجمة على صينية.", "Pipe through a star nozzle onto a tray."),
   S("اخبزيها على 180 درجة حتى تحمرّ الأطراف.", "Bake at 180°C until the edges colour.", 12)])

C("sugar-cookies", "cookie", "بسكويت السكر للتزيين", "Decorating Sugar Cookies", 60, 24, 2,
  [(225, "g", "زبدة", "butter"), (1, "cup", "سكر", "sugar"), (1, "pc", "بيضة", "egg"), (1, "tsp", "فانيليا", "vanilla"), (2.75, "cup", "دقيق", "flour"),
   (1, "tsp", "بيكنج باودر", "baking powder"), (2, "cup", "سكر بودرة مع بياض بيض للتزيين", "icing sugar and egg white for icing")],
  [S("اخفقي الزبدة والسكر والبيضة والفانيليا، ثم أضيفي الدقيق والبيكنج باودر.", "Cream the butter, sugar, egg and vanilla, then add the flour and baking powder."),
   S("بردّي العجينة ثم افرديها بسمك نصف سنتيمتر واقطعيها بالقوالب.", "Chill, roll to half a centimetre and cut shapes.", 30),
   S("اخبزيها على 180 درجة.", "Bake at 180°C.", 9),
   S("زيّنيها بالآيسنج بعد أن تبرد تمامًا.", "Decorate with icing once completely cool.")])

C("peanut-butter-cookies", "cookie", "كوكيز زبدة الفول السوداني", "Peanut Butter Cookies", 25, 20, 1,
  [(1, "cup", "زبدة فول سوداني", "peanut butter"), (0.75, "cup", "سكر بني", "brown sugar"), (1, "pc", "بيضة", "egg"), (0.5, "tsp", "بيكنج صودا", "baking soda")],
  [S("اخلطي كل المكونات حتى تتماسك.", "Mix everything into a dough."),
   S("شكّليها كرات واضغطيها بالشوكة على شكل شبكة.", "Roll into balls and press a criss-cross with a fork."),
   S("اخبزيها على 175 درجة.", "Bake at 175°C.", 10)])

C("shortbread", "cookie", "شورت بريد", "Shortbread", 45, 16, 1,
  [(225, "g", "زبدة طرية", "soft butter"), (0.5, "cup", "سكر", "sugar"), (2, "cup", "دقيق", "flour"), (0.25, "cup", "نشا", "cornstarch")],
  [S("اخفقي الزبدة والسكر، ثم أضيفي الدقيق والنشا.", "Cream the butter and sugar, then work in the flour and starch."),
   S("اضغطيها في صينية واخزيها بالشوكة وقطّعيها أصابع.", "Press into a tin, prick and mark into fingers."),
   S("اخبزيها على 160 درجة حتى تصبح ذهبية فاتحة.", "Bake at 160°C until pale golden.", 30)])

C("biscotti", "cookie", "بسكوتي باللوز", "Almond Biscotti", 60, 24, 2,
  [(2, "cup", "دقيق", "flour"), (0.75, "cup", "سكر", "sugar"), (1, "tsp", "بيكنج باودر", "baking powder"), (3, "pc", "بيض", "eggs"), (1, "cup", "لوز كامل", "whole almonds"),
   (1, "tsp", "بشر برتقال", "orange zest")],
  [S("اخلطي كل المكونات حتى تصبح عجينة لزجة.", "Mix everything into a sticky dough."),
   S("شكّليها إصبعين طويلين واخبزيهما على 175 درجة.", "Shape into two logs and bake at 175°C.", 25),
   S("اتركيهما يبردان قليلًا ثم قطّعيهما شرائح مائلة.", "Cool slightly and slice diagonally.", 10),
   S("أعيدي الشرائح للفرن حتى تجف وتقرمش.", "Bake the slices again until dry and crisp.", 15)])

C("macarons-coconut", "ball", "ماكرون جوز الهند", "Coconut Macaroons", 30, 20, 1,
  [(3, "cup", "جوز هند مبشور", "desiccated coconut"), (0.66, "cup", "حليب مكثف", "condensed milk"), (2, "pc", "بياض بيض", "egg whites"), (1, "tsp", "فانيليا", "vanilla"),
   (100, "g", "شوكولاتة مذابة", "melted chocolate")],
  [S("اخلطي جوز الهند مع الحليب المكثف والفانيليا.", "Mix the coconut with the condensed milk and vanilla."),
   S("اخفقي البياض حتى يتماسك وقلّبيه مع الخليط.", "Whisk the whites stiff and fold in."),
   S("شكّلي أكوامًا صغيرة واخبزيها على 165 درجة حتى تحمرّ.", "Shape small mounds and bake at 165°C until golden.", 22),
   S("اغمسي قاعدتها في الشوكولاتة.", "Dip the bases in chocolate.")])

C("french-macarons", "cookie", "ماكرون فرنسي", "French Macarons", 90, 20, 3,
  [(100, "g", "لوز مطحون ناعم", "fine almond flour"), (100, "g", "سكر بودرة", "icing sugar"), (75, "g", "بياض بيض", "egg whites"), (75, "g", "سكر ناعم", "caster sugar"),
   (null, "pc", "صبغة جل", "gel colouring"), (1, "cup", "حشوة كريمة زبدة أو غاناش", "buttercream or ganache filling")],
  [S("انخلي اللوز والسكر البودرة معًا.", "Sift the almond flour and icing sugar together."),
   S("اخفقي البياض مع السكر الناعم تدريجيًا حتى مرنغ لامع ثابت، وأضيفي الصبغة.", "Whisk the whites, adding caster sugar gradually, to a stiff glossy meringue, and add colour.", 8),
   S("قلّبي اللوز في المرنغ حتى يسيل الخليط كالشريط.", "Fold in the almond mix until the batter flows like a ribbon."),
   S("اعصري دوائر صغيرة، واتركيها حتى يجف سطحها.", "Pipe small rounds and leave until a skin forms.", 30),
   S("اخبزيها على 150 درجة، وبعد أن تبرد احشيها.", "Bake at 150°C and sandwich with filling once cool.", 15)],
  tip=("الوزن بالميزان مهم جدًا في الماكرون.", "Weighing with a scale really matters for macarons."))

C("ginger-cookies", "cookie", "كوكيز الزنجبيل", "Ginger Cookies", 30, 24, 1,
  [(115, "g", "زبدة", "butter"), (0.75, "cup", "سكر بني", "brown sugar"), (1, "pc", "بيضة", "egg"), (0.25, "cup", "عسل أسود", "molasses"), (2, "cup", "دقيق", "flour"),
   (2, "tsp", "زنجبيل", "ginger"), (1, "tsp", "قرفة", "cinnamon"), (1, "tsp", "بيكنج صودا", "baking soda")],
  [S("اخفقي الزبدة والسكر والبيضة والعسل الأسود.", "Cream the butter, sugar, egg and molasses."),
   S("أضيفي الدقيق والبهارات والصودا.", "Add the flour, spices and soda."),
   S("دحرجي الكرات في السكر واخبزيها على 175 درجة.", "Roll balls in sugar and bake at 175°C.", 10)])

C("brownie-cookies", "cookie", "كوكيز البراونيز", "Brownie Cookies", 30, 18, 2,
  [(200, "g", "شوكولاتة داكنة", "dark chocolate"), (50, "g", "زبدة", "butter"), (2, "pc", "بيض", "eggs"), (0.75, "cup", "سكر", "sugar"), (0.5, "cup", "دقيق", "flour"),
   (0.5, "tsp", "بيكنج باودر", "baking powder")],
  [S("ذوّبي الشوكولاتة والزبدة.", "Melt the chocolate and butter."),
   S("اخفقي البيض والسكر حتى يثقل جدًا، ثم أضيفي الشوكولاتة.", "Whisk the eggs and sugar until very thick, then add the chocolate.", 5),
   S("قلّبي الدقيق والبيكنج باودر واتركي الخليط يرتاح.", "Fold in the flour and baking powder and rest the batter.", 10),
   S("ضعي ملاعق على صينية واخبزيها على 175 درجة.", "Spoon onto a tray and bake at 175°C.", 9)])

C("thumbprint-jam", "cookie", "بسكويت المربى", "Jam Thumbprint Cookies", 35, 24, 1,
  [(200, "g", "زبدة", "butter"), (0.5, "cup", "سكر", "sugar"), (1, "pc", "صفار بيض", "egg yolk"), (2, "cup", "دقيق", "flour"), (0.5, "cup", "مربى", "jam")],
  [S("اعجني الزبدة والسكر والصفار مع الدقيق.", "Work the butter, sugar and yolk with the flour."),
   S("شكّلي كرات واضغطي في وسطها بإصبعك.", "Roll balls and press a dip in each with your thumb."),
   S("املئي الحفرة بالمربى واخبزيها على 175 درجة.", "Fill with jam and bake at 175°C.", 14)])

C("snickerdoodles", "cookie", "كوكيز القرفة", "Snickerdoodles", 30, 20, 1,
  [(115, "g", "زبدة", "butter"), (0.75, "cup", "سكر", "sugar"), (1, "pc", "بيضة", "egg"), (1.5, "cup", "دقيق", "flour"), (1, "tsp", "بيكنج باودر", "baking powder"),
   (2, "tbsp", "سكر بالقرفة", "cinnamon sugar")],
  [S("اخفقي الزبدة والسكر والبيضة، وأضيفي الدقيق والبيكنج باودر.", "Cream the butter, sugar and egg and add the flour and baking powder."),
   S("دحرجي الكرات في السكر بالقرفة.", "Roll balls in cinnamon sugar."),
   S("اخبزيها على 180 درجة.", "Bake at 180°C.", 10)])

C("oat-healthy-cookies", "cookie", "كوكيز الشوفان والموز بدون سكر", "Sugar-Free Banana Oat Cookies", 20, 12, 1,
  [(2, "pc", "موز ناضج", "ripe bananas"), (1.5, "cup", "شوفان", "oats"), (0.25, "cup", "زبيب أو شوكولاتة داكنة", "raisins or dark chocolate"), (0.5, "tsp", "قرفة", "cinnamon")],
  [S("اهرسي الموز واخلطيه مع الشوفان والقرفة والزبيب.", "Mash the bananas and mix with the oats, cinnamon and raisins."),
   S("ضعي أقراصًا على صينية مبطنة.", "Form discs on a lined tray."),
   S("اخبزيها على 180 درجة.", "Bake at 180°C.", 15)], tags=["healthy"])

C("almond-crescents", "cookie", "هلاليات اللوز", "Almond Crescents", 35, 30, 1,
  [(200, "g", "زبدة", "butter"), (0.33, "cup", "سكر", "sugar"), (1, "cup", "لوز مطحون", "ground almonds"), (2, "cup", "دقيق", "flour"), (1, "cup", "سكر بودرة للتغطية", "icing sugar for coating")],
  [S("اعجني الزبدة والسكر واللوز والدقيق.", "Knead the butter, sugar, almonds and flour together."),
   S("شكّليها هلالات صغيرة.", "Shape into small crescents."),
   S("اخبزيها على 170 درجة حتى تصبح ذهبية فاتحة.", "Bake at 170°C until pale golden.", 15),
   S("دحرجيها في السكر البودرة وهي دافئة.", "Roll in icing sugar while warm.")])

C("florentines", "cookie", "فلورنتين", "Florentines", 30, 16, 2,
  [(50, "g", "زبدة", "butter"), (0.33, "cup", "سكر", "sugar"), (2, "tbsp", "عسل", "honey"), (2, "tbsp", "دقيق", "flour"), (1, "cup", "لوز شرائح", "flaked almonds"),
   (100, "g", "شوكولاتة مذابة", "melted chocolate")],
  [S("ذوّبي الزبدة والسكر والعسل، ثم أضيفي الدقيق واللوز.", "Melt the butter, sugar and honey, then stir in the flour and almonds.", 3),
   S("ضعي ملاعق صغيرة متباعدة على صينية مبطنة.", "Drop teaspoons well apart on a lined tray."),
   S("اخبزيها على 180 درجة حتى تصبح ذهبية.", "Bake at 180°C until golden.", 9),
   S("ادهني ظهرها بالشوكولاتة بعد أن تبرد.", "Brush the backs with chocolate once cool.")])

C("cheese-straws-sweet", "roll", "أصابع البف بالسكر والقرفة", "Cinnamon Sugar Puff Twists", 25, 20, 1,
  [(250, "g", "عجينة باف باستري", "puff pastry"), (3, "tbsp", "زبدة مذابة", "melted butter"), (0.25, "cup", "سكر بالقرفة", "cinnamon sugar")],
  [S("افردي العجينة وادهنيها بالزبدة ورشّي السكر بالقرفة.", "Roll out the pastry, brush with butter and sprinkle with cinnamon sugar."),
   S("قطّعيها شرائح ولفّي كل شريحة.", "Cut into strips and twist each one."),
   S("اخبزيها على 200 درجة حتى تحمرّ.", "Bake at 200°C until golden.", 13)])

C("palmiers", "cookie", "بالميير", "Palmiers", 30, 24, 1,
  [(250, "g", "عجينة باف باستري", "puff pastry"), (0.5, "cup", "سكر", "sugar")],
  [S("افردي العجينة على سطح مرشوش بالسكر، ورشّي سكرًا على الوجه.", "Roll the pastry on a sugared surface and sprinkle more on top."),
   S("اطوي الجانبين نحو الوسط مرتين ثم أطبقيهما.", "Fold both sides to the middle twice, then close like a book."),
   S("قطّعيها شرائح واخبزيها على 200 درجة، واقلبيها في المنتصف.", "Slice and bake at 200°C, turning halfway.", 16)])

C("crinkle-cookies", "ball", "كوكيز الشوكولاتة المتشققة", "Chocolate Crinkle Cookies", 30, 24, 1,
  [(0.5, "cup", "كاكاو", "cocoa"), (1, "cup", "سكر", "sugar"), (0.25, "cup", "زيت", "oil"), (2, "pc", "بيض", "eggs"), (1, "cup", "دقيق", "flour"), (1, "tsp", "بيكنج باودر", "baking powder"),
   (0.5, "cup", "سكر بودرة", "icing sugar")],
  [S("اخلطي الكاكاو والسكر والزيت، ثم البيض، ثم الدقيق والبيكنج باودر.", "Mix the cocoa, sugar and oil, then the eggs, then the flour and baking powder."),
   S("بردّي العجينة حتى تتماسك.", "Chill the dough until firm.", 60),
   S("شكّلي كرات ودحرجيها في السكر البودرة بكثافة.", "Roll balls and coat thickly in icing sugar."),
   S("اخبزيها على 175 درجة.", "Bake at 175°C.", 11)])

C("tahini-cookies", "cookie", "كوكيز الطحينة", "Tahini Cookies", 30, 20, 1,
  [(0.5, "cup", "طحينة", "tahini"), (0.5, "cup", "سكر", "sugar"), (60, "g", "زبدة", "butter"), (1.25, "cup", "دقيق", "flour"), (0.5, "tsp", "بيكنج باودر", "baking powder"),
   (2, "tbsp", "سمسم", "sesame")],
  [S("اخفقي الطحينة والسكر والزبدة.", "Beat the tahini, sugar and butter."),
   S("أضيفي الدقيق والبيكنج باودر.", "Add the flour and baking powder."),
   S("شكّلي كرات واضغطيها في السمسم، واخبزيها على 175 درجة.", "Roll balls, press into sesame and bake at 175°C.", 13)])

C("date-bars", "tray", "أصابع التمر والشوفان", "Date Oat Bars", 45, 16, 1,
  [(300, "g", "تمر", "dates"), (0.5, "cup", "ماء", "water"), (1.5, "cup", "شوفان", "oats"), (1, "cup", "دقيق", "flour"), (0.5, "cup", "سكر بني", "brown sugar"),
   (115, "g", "زبدة مذابة", "melted butter")],
  [S("اطهي التمر مع الماء حتى يصبح معجونًا.", "Cook the dates with the water to a paste.", 5),
   S("اخلطي الشوفان والدقيق والسكر والزبدة.", "Mix the oats, flour, sugar and butter."),
   S("اضغطي نصف الخليط في صينية، ثم التمر، ثم الباقي.", "Press half into a tin, then the dates, then the rest."),
   S("اخبزيها على 180 درجة ثم قطّعيها بعد أن تبرد.", "Bake at 180°C and cut once cool.", 30)])

C("anzac-biscuits", "cookie", "بسكويت الشوفان وجوز الهند", "Oat and Coconut Biscuits", 25, 20, 1,
  [(1, "cup", "شوفان", "oats"), (1, "cup", "دقيق", "flour"), (0.75, "cup", "جوز هند", "coconut"), (0.75, "cup", "سكر بني", "brown sugar"), (115, "g", "زبدة", "butter"),
   (2, "tbsp", "عسل", "honey"), (0.5, "tsp", "بيكنج صودا", "baking soda"), (2, "tbsp", "ماء مغلي", "boiling water")],
  [S("اخلطي الشوفان والدقيق وجوز الهند والسكر.", "Mix the oats, flour, coconut and sugar."),
   S("ذوّبي الزبدة مع العسل، وأضيفي الصودا المذابة في الماء المغلي.", "Melt the butter with honey and add the soda dissolved in boiling water."),
   S("اجمعي الخليطين واخبزي أقراصًا على 170 درجة.", "Combine and bake flattened balls at 170°C.", 12)])

C("lemon-crinkle", "ball", "كوكيز الليمون", "Lemon Crinkle Cookies", 30, 20, 1,
  [(115, "g", "زبدة", "butter"), (0.75, "cup", "سكر", "sugar"), (1, "pc", "بيضة", "egg"), (1, "tbsp", "بشر ليمون", "lemon zest"), (2, "tbsp", "عصير ليمون", "lemon juice"),
   (1.75, "cup", "دقيق", "flour"), (1, "tsp", "بيكنج باودر", "baking powder"), (0.5, "cup", "سكر بودرة", "icing sugar")],
  [S("اخفقي الزبدة والسكر والبيضة والليمون.", "Cream the butter, sugar, egg and lemon."),
   S("أضيفي الدقيق والبيكنج باودر.", "Add the flour and baking powder."),
   S("دحرجي الكرات في السكر البودرة واخبزيها على 175 درجة.", "Roll balls in icing sugar and bake at 175°C.", 11)])

C("linzer", "cookie", "بسكويت لينزر بالمربى", "Linzer Cookies", 60, 18, 2,
  [(200, "g", "زبدة", "butter"), (0.5, "cup", "سكر", "sugar"), (1, "pc", "بيضة", "egg"), (1, "cup", "لوز مطحون", "ground almonds"), (2, "cup", "دقيق", "flour"),
   (0.5, "cup", "مربى توت", "raspberry jam"), (2, "tbsp", "سكر بودرة", "icing sugar")],
  [S("اعجني الزبدة والسكر والبيضة واللوز والدقيق، وبردّيها.", "Make a dough of the butter, sugar, egg, almonds and flour and chill.", 30),
   S("افرديها واقطعي دوائر، واقطعي نافذة صغيرة في نصفها.", "Roll out, cut rounds and cut a small window in half of them."),
   S("اخبزيها على 175 درجة.", "Bake at 175°C.", 10),
   S("ادهني المربى على القطع الكاملة وغطّيها بالمثقوبة المرشوشة بالسكر.", "Spread jam on the whole rounds and top with the sugared window rounds.")])

C("no-bake-cookies", "cookie", "كوكيز بدون فرن", "No-Bake Chocolate Oat Cookies", 15, 20, 1,
  [(0.5, "cup", "زبدة", "butter"), (1, "cup", "سكر", "sugar"), (0.5, "cup", "حليب", "milk"), (3, "tbsp", "كاكاو", "cocoa"), (0.5, "cup", "زبدة فول سوداني", "peanut butter"),
   (2.5, "cup", "شوفان", "oats")],
  [S("اغلي الزبدة والسكر والحليب والكاكاو دقيقة كاملة.", "Boil the butter, sugar, milk and cocoa for one full minute.", 1),
   S("أضيفي زبدة الفول السوداني والشوفان.", "Stir in the peanut butter and oats."),
   S("ضعي ملاعق على ورق زبدة واتركيها تتماسك.", "Drop spoonfuls on baking paper and leave to set.", 30)], tags=["quick"])

C("kaak-sesame", "donut", "كعك بالسمسم", "Sesame Ka'ak Rings", 60, 20, 2,
  [(3, "cup", "دقيق", "flour"), (0.5, "cup", "سكر", "sugar"), (0.75, "cup", "زيت", "oil"), (0.75, "cup", "حليب دافئ", "warm milk"), (1, "tsp", "خميرة", "yeast"),
   (1, "tsp", "محلب", "mahlab"), (1, "tsp", "يانسون مطحون", "ground anise"), (0.5, "cup", "سمسم", "sesame")],
  [S("اعجني كل المكونات ما عدا السمسم حتى تتماسك، واتركيها ترتاح.", "Knead everything except the sesame into a dough and rest.", 30),
   S("شكّليها حلقات صغيرة، وادهنيها بالحليب واغمسيها في السمسم.", "Shape small rings, brush with milk and dip in sesame."),
   S("اخبزيها على 180 درجة حتى تحمرّ.", "Bake at 180°C until golden.", 18)])

C("maamoul-cookies-ajwa-bites", "cookie", "بسكويت التمر", "Date-Filled Cookies", 45, 24, 2,
  [(2.5, "cup", "دقيق", "flour"), (150, "g", "زبدة", "butter"), (0.25, "cup", "سكر", "sugar"), (1, "pc", "بيضة", "egg"), (3, "tbsp", "حليب", "milk"), (300, "g", "عجوة", "date paste")],
  [S("اعجني الدقيق والزبدة والسكر والبيضة والحليب.", "Knead the flour, butter, sugar, egg and milk."),
   S("افرديها شرائح وضعي في وسطها أصابع من العجوة، ثم أغلقيها.", "Roll into strips, lay a rope of dates down the middle and close."),
   S("قطّعيها قطعًا واخبزيها على 180 درجة.", "Cut into pieces and bake at 180°C.", 18)])

C("coconut-cookies", "cookie", "بسكويت جوز الهند المقرمش", "Crispy Coconut Cookies", 25, 24, 1,
  [(115, "g", "زبدة", "butter"), (0.66, "cup", "سكر", "sugar"), (1, "pc", "بيضة", "egg"), (1, "cup", "جوز هند", "coconut"), (1.25, "cup", "دقيق", "flour"),
   (0.5, "tsp", "بيكنج باودر", "baking powder")],
  [S("اخفقي الزبدة والسكر والبيضة.", "Cream the butter, sugar and egg."),
   S("أضيفي جوز الهند والدقيق والبيكنج باودر.", "Add the coconut, flour and baking powder."),
   S("اخبزي أقراصًا على 175 درجة حتى تحمرّ.", "Bake discs at 175°C until golden.", 12)])

C("red-velvet-cookies", "cookie", "كوكيز الريد فيلفت", "Red Velvet Cookies", 30, 18, 1,
  [(115, "g", "زبدة", "butter"), (0.75, "cup", "سكر", "sugar"), (1, "pc", "بيضة", "egg"), (1, "tbsp", "صبغة حمراء", "red colouring"), (1.5, "cup", "دقيق", "flour"),
   (2, "tbsp", "كاكاو", "cocoa"), (0.5, "tsp", "بيكنج صودا", "baking soda"), (0.75, "cup", "شوكولاتة بيضاء", "white chocolate chips")],
  [S("اخفقي الزبدة والسكر والبيضة والصبغة.", "Cream the butter, sugar, egg and colouring."),
   S("أضيفي الدقيق والكاكاو والصودا، ثم الشوكولاتة.", "Add the flour, cocoa and soda, then the chocolate."),
   S("اخبزي كرات منها على 175 درجة.", "Bake balls at 175°C.", 11)])

C("granola-bars", "tray", "أصابع الجرانولا", "Chewy Granola Bars", 35, 12, 1,
  [(2, "cup", "شوفان", "oats"), (0.5, "cup", "عسل", "honey"), (0.33, "cup", "زبدة فول سوداني", "peanut butter"), (0.5, "cup", "مكسرات مجروشة", "chopped nuts"),
   (0.5, "cup", "فواكه مجففة", "dried fruit")],
  [S("سخّني العسل وزبدة الفول حتى يذوبا.", "Warm the honey and peanut butter until runny."),
   S("أضيفي الشوفان والمكسرات والفواكه.", "Stir in the oats, nuts and fruit."),
   S("اضغطيها في صينية مبطنة واخبزيها على 175 درجة.", "Press into a lined tin and bake at 175°C.", 20),
   S("قطّعيها بعد أن تبرد تمامًا.", "Cut when completely cool.")], tags=["healthy"])

C("chocolate-dipped-biscuits", "cookie", "أصابع البسكويت بالشوكولاتة", "Chocolate-Dipped Biscuit Sticks", 40, 24, 1,
  [(200, "g", "زبدة", "butter"), (0.5, "cup", "سكر بودرة", "icing sugar"), (2, "cup", "دقيق", "flour"), (1, "tsp", "فانيليا", "vanilla"), (150, "g", "شوكولاتة مذابة", "melted chocolate"),
   (2, "tbsp", "مكسرات ناعمة", "finely chopped nuts")],
  [S("اعجني الزبدة والسكر والفانيليا والدقيق.", "Knead the butter, sugar, vanilla and flour."),
   S("شكّليها أصابع رفيعة واخبزيها على 175 درجة.", "Roll thin sticks and bake at 175°C.", 13),
   S("اغمسي طرفها في الشوكولاتة ثم المكسرات.", "Dip one end in chocolate, then nuts.")])
