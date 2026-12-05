"""Original, untested home recreations; public sources checked December 5, 2026."""

UNAVAILABLE_REHEAT = ('Detailed reheating directions were not available in the retrieved public page. '
                      'Follow the instructions on your delivered package; the home method below is not a reheating guide.')

recipes = [
    dict(
        id='11610', short='Mission-style vegetable burrito',
        yield_='4 large burritos', time='About 65 minutes, plus 15 minutes to press tofu',
        basis='The listing describes roasted tofu, mushrooms, kale, and butternut squash with adobo seasoning, rice, black beans, sofrito, three cheeses, salsa verde, and Mexican crema in a griddled flour tortilla.',
        groups={
            'Roasted filling': [
                '8 oz (225 g) firm tofu, drained, pressed, and diced',
                '2 cups peeled butternut squash in ½-inch cubes',
                '8 oz (225 g) cremini mushrooms, sliced',
                '2 cups chopped kale, thick stems removed',
                '2 tbsp olive oil', '1 tsp ground cumin', '1 tsp dried oregano',
                '½ tsp sweet paprika', '¼ tsp fine salt', '¼ tsp black pepper',
                'Small pinch each ground allspice and cinnamon',
            ],
            'Rice, beans, and assembly': [
                '½ cup dry basmati rice, rinsed', '1 cup water, or amount specified by rice package',
                '1 tbsp olive oil', '½ onion, finely diced', '½ red bell pepper, finely diced',
                '2 garlic cloves, minced', '1 tsp minced chipotle in adobo',
                '1 can (15 oz) black beans, drained and rinsed', '2 tbsp water for beans',
                'Salt to taste', '4 extra-large flour tortillas, about 12 inches',
                '⅓ cup each shredded pepper jack, white cheddar, and Oaxaca cheese',
                '2 tsp oil for griddling', '½ cup Mexican crema for serving',
            ],
            'Salsa verde': [
                '8 oz (225 g) tomatillos, husked and rinsed', '½ jalapeño, seeded for less heat',
                '¼ onion, cut into wedges', '1 garlic clove, peeled',
                '¼ cup cilantro leaves', '1 tbsp lime juice', '¼ tsp fine salt, then to taste',
            ],
        },
        steps=[
            'Heat oven to 425°F. Toss squash, tofu, and mushrooms with filling oil and seasonings. Spread on a large sheet, using two if crowded. Roast 25–35 minutes, turning halfway, until squash is tender. Add kale for the last 5 minutes and stir so it wilts without burning.',
            'Meanwhile, simmer rice with its water according to the package. Rest covered off heat for 5 minutes. Heat 1 tbsp oil in a skillet; soften diced onion and bell pepper for 6–8 minutes. Add garlic and chipotle for 30 seconds, then beans and 2 tbsp water. Simmer 5 minutes, mash a few beans, and season to taste.',
            'Place tomatillos, jalapeño, onion wedges, and garlic in a saucepan and just cover with water. Simmer 8–10 minutes until tomatillos soften. Drain, let cool briefly, then blend with cilantro, lime, and salt. Leave slightly textured; taste before adding more salt.',
            'Warm tortillas until pliable. Divide rice, beans, roasted filling, and cheeses among them, leaving a generous border. Fold sides inward, then roll tightly from the bottom. If your tortillas are smaller, make extra burritos rather than overfilling.',
            'Brush a skillet with griddling oil. Cook burritos in batches over medium-low heat, seam-side down first, for 3–4 minutes per side, until browned and the filling is hot. Serve salsa verde and crema separately.',
        ],
        notes='The adobo blend, sofrito, salsa, quantities, and cooking method are original untested estimates, not Jose Garces’s formulas. This simplified home blend does not reproduce every listed spice or commercial additive. Contains dairy, soy, and wheat; cheese rennet and tortilla ingredients vary by brand.',
        reheat=UNAVAILABLE_REHEAT,
    ),
    dict(
        id='10792', short='Spicy dal makhani, cumin rice & mango salad',
        yield_='4 servings', time='About 2 hours, plus overnight soaking',
        basis='The listing pairs creamy black lentils and kidney beans in spiced tomato sauce with cumin basmati rice and mango salad. Ginger, garlic, garam masala, cream, butter, mustard seeds, curry leaf, and fenugreek appear in the ingredient names.',
        groups={
            'Dal': [
                '¾ cup dry whole black urad dal, rinsed and soaked overnight in plenty of water',
                '4 cups fresh water for simmering, plus more as needed',
                '1 cup canned kidney beans, drained and rinsed (not dry beans)',
                '2 tbsp butter', '½ red onion, finely diced', '3 garlic cloves, minced',
                '1 tbsp grated fresh ginger', '1 cup crushed canned tomatoes',
                '½ cup tomato purée', '1 tsp ground cumin', '1 tsp garam masala',
                '¼ tsp turmeric', '⅛–¼ tsp cayenne, to taste',
                '½ tsp dried fenugreek leaves, crushed (home choice)',
                '½ cup heavy cream', '½ tsp fine salt, then to taste',
            ],
            'Cumin rice': [
                '¾ cup basmati rice, rinsed', '1½ cups water, or amount specified by rice package',
                '1 tbsp butter', '1 tsp cumin seeds', '¼ tsp fine salt',
            ],
            'Mango salad': [
                '1 large ripe mango, peeled and diced', '2 tbsp finely diced red onion',
                '¼ Thai green chili, finely minced, optional', '1 tsp avocado oil',
                '¼ tsp mustard seeds', '4 fresh curry leaves, washed and thoroughly dried',
                'Pinch of fine salt',
            ],
        },
        steps=[
            'Drain soaked urad and put in a saucepan with 4 cups fresh water. Bring to a boil, then simmer partly covered for 60–90 minutes, or until very soft, adding water to keep submerged. Do not proceed while the centers are firm. Add canned kidney beans for the final 10 minutes.',
            'In a separate heavy pan, melt 2 tbsp butter over medium heat. Soften onion for 6–8 minutes. Add garlic and ginger for 1 minute; stir in ground cumin, garam masala, turmeric, and cayenne for 20 seconds. Add tomatoes and purée and simmer 10 minutes, stirring.',
            'Transfer cooked lentils and beans with about 1 cup of their cooking liquid to the tomato mixture. Mash some against the side of the pan. Simmer gently for 20–30 minutes, stirring often and adding liquid as needed. Add fenugreek, cream, and salt; simmer gently 5 more minutes. Adjust thickness and seasoning.',
            'For rice, melt its tablespoon butter in a saucepan. Stir cumin seeds over medium heat for 30 seconds until fragrant. Add rice, water, and salt. Cook covered according to rice package directions, then rest off heat 5 minutes and fluff.',
            'For salad, heat avocado oil in a small pan over medium-low heat. Add mustard seeds and cover until they begin to pop. Turn off heat, carefully add dry curry leaves, and stand back from any sputtering. Cool the tempered oil, then toss it with mango, red onion, optional chili, and a pinch of salt.',
            'Serve dal with rice and cool mango salad alongside. Adjust chili cautiously: the fresh chili can be much hotter than the dal.',
        ],
        notes='Whole black urad, dried fenugreek leaves, the mango tempering, and all proportions are home interpretations; the page only says black lentils and fenugreek. It mentions Kashmiri chili in its description but lists cayenne, used here. Canned kidney beans simplify the method. This is an untested reconstruction, not the chef’s recipe.',
        reheat=UNAVAILABLE_REHEAT,
    ),
    dict(
        id='7503', short='Pumpkin spice cake jars with cream cheese frosting',
        yield_='6 small dessert jars, about 8 oz capacity each',
        time='About 55 minutes active/baking time, plus complete cooling and 30 minutes chilling',
        basis='The page describes layers of spiced pumpkin cake and cream cheese frosting. Its ingredient list includes pumpkin purée, buttermilk, oil, egg, flour, butter, cream cheese, powdered sugar, and warm spices.',
        groups={
            'Pumpkin cake': [
                '1 cup (125 g) all-purpose flour', '½ tsp baking powder', '¼ tsp baking soda',
                '1 tsp ground cinnamon', '¼ tsp ground ginger', '¼ tsp ground nutmeg',
                'Pinch of ground cloves', '¼ tsp fine salt',
                '¾ cup (170 g) plain pumpkin purée, not pie filling',
                '½ cup (100 g) granulated sugar', '⅓ cup neutral oil', '1 large egg',
                '¼ cup buttermilk', '1 tsp vanilla extract',
                'Oil or cooking spray for the baking pan',
            ],
            'Cream cheese frosting': [
                '6 oz (170 g) cream cheese, softened', '3 tbsp (42 g) unsalted butter, softened',
                '¾ cup (90 g) powdered sugar, sifted', '½ tsp vanilla extract',
            ],
        },
        steps=[
            'Heat oven to 350°F. Lightly grease an 8-inch square metal baking pan and line its base with parchment. Whisk flour, baking powder, baking soda, spices, and salt in a bowl.',
            'In a second bowl, whisk pumpkin, granulated sugar, oil, egg, buttermilk, and vanilla until smooth. Fold in dry ingredients just until no flour pockets remain. Spread evenly in the pan.',
            'Bake 22–30 minutes, checking the center with a toothpick; it should emerge without wet batter. Baking time is an estimate, so use this doneness check. Let cool 15 minutes in the pan, then transfer to a rack and cool completely.',
            'Beat softened butter and cream cheese until smooth. Add powdered sugar gradually, then vanilla, and beat just until creamy. If loose, chill briefly before assembling; do not frost warm cake.',
            'Cut cooled cake into small cubes. Divide half among six clean dessert jars or glasses, spoon on half the frosting, and repeat. Chill for 30 minutes before serving. Bake the cake in the pan, not in the serving jars. Keep assembled jars refrigerated; these are fresh desserts, not shelf-stable preserves.',
        ],
        notes='Original, untested small-batch interpretation; cake-to-frosting ratio and baking formula are estimated. The public label includes vinegar, but this home version relies on buttermilk and omits separate vinegar. Yield and nutrition are not matched to the commercial jar.',
        reheat='The public listing tags this dessert as eaten cold. Detailed serving instructions were not available; follow your package directions.',
    ),
    dict(
        id='10111091', short='Espresso brown butter chocolate chip cookies',
        yield_='12 medium cookies', time='About 45 minutes, plus 1 hour chilling',
        basis='The page identifies browned butter, espresso, chocolate, and a small amount of white miso. The ingredient list names both brown and white sugar, egg, flour, baking soda, vanilla paste, and salt flakes.',
        groups={
            'Cookie dough': [
                '½ cup (113 g) unsalted butter',
                'Water as needed to restore browned butter to 113 g after cooling',
                '½ cup (100 g) packed light brown sugar', '¼ cup (50 g) granulated sugar',
                '1 tbsp white miso', '1 large egg', '1 tsp vanilla paste or vanilla extract',
                '2 tsp instant espresso powder', '1¼ cups (155 g) all-purpose flour',
                '½ tsp baking soda', '¾ cup (130 g) semisweet chocolate chunks or chips',
                'Small pinch flaky salt for topping, optional',
            ],
        },
        steps=[
            'Melt butter in a light-colored saucepan over medium-low heat, stirring often. Continue until the milk solids turn golden brown and smell toasted, about 5–8 minutes. Immediately scrape into a heatproof bowl, including browned bits. Cool until no longer hot. Weigh and stir in enough water to restore the total to 113 g; do not add water to hot fat.',
            'Whisk cooled browned butter with both sugars and miso. Whisk in egg, vanilla, and espresso powder. Separately mix flour and baking soda, then fold into the wet mixture until just combined. Fold in chocolate. Cover and refrigerate at least 1 hour until firm enough to scoop.',
            'Heat oven to 350°F. Line two baking sheets with parchment. Divide dough into 12 equal balls and arrange six per sheet with at least 2 inches between them. Add a tiny pinch of flaky salt if desired; miso already contributes salt.',
            'Bake one sheet at a time for 10–13 minutes until the edges are golden and set and the centers no longer look wet, checking early because cookie size and ovens vary. Rest on the baking sheet for 10 minutes before moving to a rack. Repeat with the other sheet.',
        ],
        notes='All amounts, the butter-water adjustment, chilling, size, and baking time are original untested estimates. The description says dark chocolate; the New York ingredient list specifies semisweet chocolate, used here. Miso brands vary in saltiness. This is not Aarthi Sampath’s published formula and does not reproduce the delivered cookie’s nutrition.',
        reheat=UNAVAILABLE_REHEAT,
    ),
]
