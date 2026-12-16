"""Orbit Squad soruları: "... olsa ne olurdu?" (2026-12-16). Her video TEK soru; sayılar NASA gezegen verilerine göre yuvarlanmıştır.
who: (gök cismi, ruh hali, balon, hareket)."""
import orbit as ENGINE

STYLE = dict(voice='af_heart', speed=1.08, band=(8, 10, 34, 190), accent=(90, 230, 255), big=(255, 190, 60))


def B(say, bg, who=(), **k): return dict(say=say, bg=bg, who=list(who), **k)


STORIES = [
 dict(id='fall_jupiter', q='WHAT IF YOU FELL INTO JUPITER?', title='What If You Fell Into Jupiter? 🪐', tags=['jupiter', 'what if'], beats=[
  B("What if you fell into Jupiter? First surprise: you would never land.", 'nebula', [('JU', 'cool', 'COME ON IN!')], prop='🚀'),
  B("Jupiter has no solid ground. It is made almost entirely of gas.", 'nebula', [('JU', 'happy', 'NO FLOOR!', 'jump')], big='NO GROUND'),
  B("First you drop through freezing clouds, with winds of hundreds of miles per hour.", 'ice', [('JU', 'shiver', '')], prop=['🌪️', '❄️']),
  B("Then it gets darker, hotter, and the pressure grows and grows.", 'eclipse', [('JU', 'angry', 'GETTING WARM?', 'shake')], prop='🔥'),
  B("In 1995 a NASA probe tried it. It lasted 58 minutes before the heat and pressure won.", 'volcano', [('JU', 'calm', 'NICE TRY')], big='58 MIN', prop='🛰️'),
  B("Would you take a one way ticket?", 'nebula', [('JU', 'love', '')], cta='YES OR NO?')]),
 dict(id='sun_gone', q='WHAT IF THE SUN DISAPPEARED?', title='What If the Sun Disappeared Right Now? ☀️', tags=['sun', 'what if', 'earth'], beats=[
  B("If the Sun vanished right now, you would not notice. At first.", 'sunlit', [('SU', 'cool', 'BYE!', 'shrink'), ('EA', 'happy', '')]),
  B("Sunlight needs eight minutes and twenty seconds to reach us. So we would still see it.", 'space', [('EA', 'calm', 'LOOKS FINE')], big='8:20'),
  B("Then, total darkness. And Earth would fly off in a straight line.", 'eclipse', [('EA', 'shock', 'WAAAH!', 'leave')]),
  B("Within about a week, most of the surface would be below freezing.", 'ice', [('EA', 'shiver', '')], big='1 WEEK', prop='🧊'),
  B("Deep in the ocean, life near hot vents could keep going for a very long time.", 'eclipse', [('EA', 'sleepy', '')], prop='🦐'),
  B("What would you do in those last eight minutes?", 'sunlit', [('SU', 'love', "I'M STAYING"), ('EA', 'love', '')], cta='TELL ME!')]),
 dict(id='no_suit', q='HOW LONG CAN YOU SURVIVE IN SPACE WITHOUT A SUIT?', title='How Long Could You Survive in Space Without a Suit? 🚀', tags=['astronaut', 'what if', 'space suit'], beats=[
  B("Movies lie about space. Without a suit, you would not explode.", 'space', [('EA', 'shock', 'REALLY?')], prop='🚀'),
  B("You would not freeze instantly either. Empty space is very bad at taking your heat away.", 'ice', [('MO', 'cool', 'I KNOW')], prop='🧊'),
  B("The real problem is air. You would stay awake for only about fifteen seconds.", 'eclipse', [('EA', 'shiver', '')], big='15 SEC', prop='🫁'),
  B("Never hold your breath. The air inside would expand and hurt your lungs.", 'nebula', [('MO', 'angry', 'BREATHE OUT!')], prop='⚠️'),
  B("If someone pulls you back inside within about ninety seconds, you would probably live.", 'space', [('EA', 'happy', 'PHEW!', 'jump')], big='90 SEC'),
  B("Did you think you would freeze?", 'space', [('EA', 'happy', ''), ('MO', 'happy', '')], cta='YES OR NO?')]),
 dict(id='venus_day', q='WHERE IS A DAY LONGER THAN A YEAR?', title='On This Planet, a Day Is Longer Than a Year 🤯', tags=['venus', 'day', 'year'], beats=[
  B("There is a planet where one day is longer than one year.", 'sunlit', [('VE', 'cool', "IT'S ME")], big='DAY > YEAR'),
  B("Venus flies around the Sun in 225 Earth days. That is its year.", 'sunlit', [('SU', 'happy', ''), ('VE', 'happy', '', 'run')], big='225 DAYS'),
  B("But it spins so slowly that one full turn takes 243 Earth days.", 'nebula', [('VE', 'sleepy', '', 'spin')], big='243 DAYS'),
  B("It even spins backwards. On Venus, the Sun rises in the west.", 'sunlit', [('VE', 'cool', 'WRONG WAY? NO.'), ('EA', 'shock', '')], prop='🌅'),
  B("So you would finish a year before the planet finished one spin.", 'party', [('VE', 'happy', 'HAPPY NEW YEAR!', 'jump')], prop='🎉'),
  B("How old would you be in Venus years?", 'sunlit', [('VE', 'love', '')], cta='DO THE MATH!')]),
 dict(id='earth_stops', q='WHAT IF EARTH STOPPED SPINNING?', title='What If Earth Suddenly Stopped Spinning? 🌍', tags=['earth', 'what if'], beats=[
  B("Right now, you are moving at up to one thousand miles per hour. You just don't feel it.", 'space', [('EA', 'cool', '', 'spin')], big='1,000 MPH'),
  B("What if Earth stopped, suddenly? You would not stop with it.", 'nebula', [('EA', 'shock', 'HOLD ON!', 'shake')]),
  B("Everything not attached to rock would keep flying east. People, cars, even the oceans.", 'nebula', [('EA', 'cry', '')], prop=['🚗', '🌊']),
  B("After that, a single day would last about a year. Six months of sun, then six months of night.", 'eclipse', [('EA', 'sleepy', '')], big='6 MONTHS', prop='🌗'),
  B("Good news: Earth only slows down by about two milliseconds per century.", 'space', [('EA', 'happy', 'RELAX!', 'jump')], big='2 MS'),
  B("Six months of day, or six months of night?", 'space', [('EA', 'happy', ''), ('MO', 'cool', '')], cta='PICK ONE!')]),
 dict(id='titan_fly', q='WHERE COULD YOU FLY LIKE A BIRD?', title='The Moon Where Humans Could Fly 🪽', tags=['titan', 'saturn', 'what if'], beats=[
  B("There is a moon where you could flap your arms and fly.", 'rings', [('TI', 'cool', 'TRY ME')], prop='🪽'),
  B("It is called Titan, and it circles Saturn.", 'rings', [('SA', 'happy', ''), ('TI', 'happy', '')]),
  B("Its gravity is only one seventh of ours. You would feel super light.", 'rings', [('TI', 'happy', '', 'rise')], big='1/7'),
  B("And its air is thicker than Earth's. So with wings on your arms, you could really take off.", 'nebula', [('TI', 'love', 'FLAP FLAP!', 'run')], prop='🪽'),
  B("Just dress warm. It is about minus 290 degrees Fahrenheit.", 'ice', [('TI', 'shiver', '')], big='-290°F', prop='🧣'),
  B("Would you jump first?", 'rings', [('TI', 'happy', '', 'jump')], cta='YES OR NO?')]),
 dict(id='moon_leaving', q='IS THE MOON LEAVING US?', title='The Moon Is Slowly Leaving Earth 🌙', tags=['moon', 'earth'], beats=[
  B("The Moon is leaving us. Right now.", 'space', [('EA', 'cry', 'DON\'T GO!'), ('MO', 'cool', '', 'leave')]),
  B("Every year it moves about one and a half inches further away.", 'space', [('MO', 'calm', 'JUST A LITTLE')], big='1.5 INCHES'),
  B("That is about as fast as your fingernails grow.", 'nebula', [('MO', 'cool', '')], prop='💅'),
  B("We know it, because astronauts left mirrors there, and scientists bounce lasers off them.", 'space', [('MO', 'shock', 'HEY, THAT TICKLES!')], prop='🔦'),
  B("It also makes our days longer. In the time of the dinosaurs, a day had about twenty-three and a half hours.", 'sunlit', [('EA', 'sleepy', '')], big='23.5 HOURS', prop='🦖'),
  B("Would you miss it?", 'space', [('EA', 'love', ''), ('MO', 'love', 'I\'LL WRITE')], cta='YES OR NO?')]),
 dict(id='saturn_float', q='WHICH PLANET WOULD FLOAT IN WATER?', title='This Planet Would Float in Your Bathtub 🛁', tags=['saturn', 'density'], beats=[
  B("One planet is so light that it would float in water.", 'rings', [('SA', 'cool', 'GUESS WHO')], prop='🛁'),
  B("It is Saturn. And it is huge. Over seven hundred Earths would fit inside.", 'rings', [('SA', 'happy', '', 'grow'), ('EA', 'shock', '')], big='700+'),
  B("But it is mostly hydrogen and helium, the same gas as in party balloons.", 'party', [('SA', 'happy', 'WHEEE!', 'rise')], prop='🎈'),
  B("On average, Saturn is lighter than the same amount of water. No other planet is.", 'rings', [('SA', 'love', '')], big='LIGHT!'),
  B("You would only need a bathtub wider than seventy thousand miles.", 'ice', [('SA', 'cry', 'TOO SMALL!')], big='70,000 MI', prop='🛁'),
  B("Which planet would sink first?", 'rings', [('SA', 'cool', ''), ('EA', 'shiver', '')], cta='GUESS!')]),
 dict(id='mars_jump', q='WHAT IF YOU CLIMBED THE BIGGEST VOLCANO ON MARS?', title='Climbing the Biggest Volcano in the Solar System 🌋', tags=['mars', 'olympus mons', 'volcano'], beats=[
  B("The tallest volcano we know makes Everest look tiny. It is on Mars.", 'volcano', [('MA', 'cool', 'MEET MY HILL')], prop='🌋'),
  B("Olympus Mons is about fourteen miles high. That is two and a half Everests.", 'volcano', [('MA', 'happy', '', 'grow')], big='14 MILES', prop='🏔️'),
  B("But climbing it would feel like a long walk. The slopes are very gentle.", 'sunlit', [('MA', 'calm', 'EASY, RIGHT?')], prop='🥾'),
  B("And you would weigh only about a third of your normal weight. You could jump almost three times higher.", 'sunlit', [('MA', 'happy', 'BOING!', 'jump')], big='38%'),
  B("It is so wide that from the top, you could not see where it ends. It is as big as Arizona.", 'volcano', [('MA', 'cool', ''), ('EA', 'shock', '')], prop='🏜️'),
  B("Would you climb it?", 'volcano', [('MA', 'love', '')], cta='YES OR NO?')]),
 dict(id='uranus_night', q='WHERE DOES THE NIGHT LAST 42 YEARS?', title='The Planet Where Night Lasts 42 Years 🌑', tags=['uranus', 'night'], beats=[
  B("Imagine going to bed at sunset, and waking up 42 years later.", 'eclipse', [('UR', 'sleepy', '')], big='42 YEARS', prop='🛏️'),
  B("That is normal at the poles of Uranus.", 'ice', [('UR', 'cool', "YES, IT'S ME")]),
  B("Uranus lies on its side. It rolls around the Sun like a ball.", 'ice', [('UR', 'shock', 'WHOA!', 'tilt')], big='98° TILT'),
  B("Scientists think something huge crashed into it, long ago.", 'belt', [('UR', 'angry', 'WHO DID THAT?!', 'shake')], prop='☄️'),
  B("One trip around the Sun takes 84 years. So each pole gets 42 years of light, then 42 years of dark.", 'sunlit', [('SU', 'happy', ''), ('UR', 'calm', '')], big='84 YEARS'),
  B("Light side or dark side?", 'ice', [('UR', 'love', '')], cta='PICK ONE!')]),
 dict(id='neptune_wind', q='WHERE IS THE WIND FASTER THAN SOUND?', title='The Fastest Winds in the Solar System 🌪️', tags=['neptune', 'wind'], beats=[
  B("The worst hurricane on Earth is nothing compared to this planet.", 'aurora', [('NE', 'cool', 'HOLD YOUR HAT')], prop='🌪️'),
  B("On Neptune, winds race at more than one thousand two hundred miles per hour.", 'ice', [('NE', 'happy', '', 'run')], big='1,200 MPH'),
  B("That is faster than the speed of sound on Earth.", 'aurora', [('EA', 'shock', 'WHAAAT?!', 'shake'), ('NE', 'cool', '')], prop='✈️'),
  B("And it is strange, because Neptune is so far away that it gets almost no sunlight.", 'eclipse', [('NE', 'shiver', '')], big='30X FARTHER'),
  B("Its storms can be as big as Earth. Some appear, and vanish within a few years.", 'nebula', [('NE', 'angry', 'GRRR!', 'shake'), ('EA', 'shiver', '')], prop='🌀'),
  B("Neptune or Jupiter: who wins the storm battle?", 'aurora', [('NE', 'angry', ''), ('JU', 'angry', '')], cta='VOTE!')]),
 dict(id='mercury_temp', q='WHERE CAN YOU BURN AND FREEZE ON THE SAME DAY?', title='Burn by Day, Freeze by Night: Mercury 🔥🧊', tags=['mercury', 'temperature'], beats=[
  B("On this planet you could burn and freeze on the same day.", 'sunlit', [('ME', 'cry', 'HELP!', 'shake')], prop=['🔥', '🧊']),
  B("Mercury is the closest planet to the Sun. At noon it reaches 800 degrees Fahrenheit.", 'sunlit', [('SU', 'cool', ''), ('ME', 'angry', 'TOO CLOSE!')], big='800°F'),
  B("That is hot enough to melt lead.", 'volcano', [('ME', 'shock', '')], prop='🫠'),
  B("But it has almost no air to keep the heat. At night it drops to minus 290.", 'ice', [('ME', 'shiver', '')], big='-290°F'),
  B("And there is even ice there, hidden in craters that never see the Sun.", 'eclipse', [('ME', 'cool', 'MY SECRET')], prop='🧊'),
  B("Too hot, or too cold?", 'sunlit', [('ME', 'happy', '')], prop=['🔥', '🧊'], cta='PICK ONE!')]),
 dict(id='pluto_year', q='WHY HAS PLUTO NEVER HAD A BIRTHDAY?', title='Pluto Still Has Not Finished One Year 🥺', tags=['pluto', 'orbit'], beats=[
  B("Since we found Pluto, it has not even finished one year.", 'space', [('PL', 'cry', 'NO BIRTHDAY...')], prop='🎂'),
  B("It was discovered in 1930, by a young man comparing photos of the night sky.", 'space', [('PL', 'shock', 'YOU FOUND ME!')], big='1930', prop='🔭'),
  B("But one trip around the Sun takes Pluto 248 Earth years.", 'belt', [('SU', 'calm', ''), ('PL', 'sleepy', '', 'run')], big='248 YEARS'),
  B("In 2006, before its first birthday, we even stopped calling it a planet.", 'eclipse', [('PL', 'angry', 'RUDE!', 'shake')], big='2006', prop='💔'),
  B("Its first full year will be complete in 2178.", 'party', [('PL', 'happy', 'SAVE THE DATE!', 'jump')], big='2178', prop='🎉'),
  B("Should Pluto be a planet again?", 'space', [('PL', 'love', '')], cta='YES OR NO?')]),
 dict(id='moon_prints', q='WHY ARE FOOTPRINTS STILL ON THE MOON?', title='Why Astronaut Footprints Are Still on the Moon 👣', tags=['moon', 'apollo', 'footprints'], beats=[
  B("Your footprints at the beach last a few minutes. On the Moon, they could last millions of years.", 'space', [('MO', 'cool', 'STILL HERE')], prop='👣'),
  B("Twelve people walked there between 1969 and 1972.", 'space', [('MO', 'happy', 'VISITORS!', 'jump')], big='12 PEOPLE', prop='🚀'),
  B("The Moon has no wind, no rain, and no rivers. Nothing washes the prints away.", 'space', [('MO', 'calm', ''), ('EA', 'shock', '')], prop='🌧️'),
  B("Only tiny space rocks slowly wear them down, over an enormous time.", 'belt', [('MO', 'angry', 'OUCH!', 'shake')], prop='☄️'),
  B("Cameras in orbit have even photographed the astronauts' tracks from above.", 'space', [('MO', 'love', 'MY BEST SIDE')], prop='📸'),
  B("What would you write in the Moon dust?", 'space', [('MO', 'happy', '')], cta='WRITE IT!')]),
]
