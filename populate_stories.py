import os
import json

stories = [
    # =========================================================================
    # CHANNEL: COSMOS & NASA (Carl Sagan, Stephen Hawking, Neil deGrasse Tyson)
    # =========================================================================
    {
        "channel": "cosmos",
        "curator": "Carl Sagan • Cosmos",
        "curator_badge": "✨ FROM THE WORK OF CARL SAGAN",
        "title": "The Pale Blue Dot: Perspective on Human Arrogance",
        "subtitle": "Voyager 1 • 6 Billion Kilometers from Earth",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/73/Pale_Blue_Dot.png/1280px-Pale_Blue_Dot.png",
        "read_time": "3 min read",
        "content": """On February 14, 1990, as Voyager 1 completed its primary planetary mission and hurtled toward interstellar space, Carl Sagan persuaded NASA to turn the spacecraft's cameras backward for one final look at Earth.

From a distance of roughly 6 billion kilometers, Earth appears as a solitary, fragile speck of dust suspended in a sunbeam—occupying less than a single pixel of the photograph.

Sagan's reflection remains one of humanity's greatest philosophical meditations:

"Look again at that dot. That's here. That's home. That's us."

There is perhaps no better demonstration of the folly of human conceits than this distant image of our tiny world. It underscores our responsibility to deal more kindly with one another, and to preserve and cherish the pale blue dot, the only home we've ever known.""",
        "source_url": "https://en.wikipedia.org/wiki/Pale_Blue_Dot",
        "key_takeaway": "The Cosmic Perspective: All human squabbles, borders, and triumphs occur on a microscopic speck in a vast celestial arena. True maturity is realizing how precious and interconnected our fragile ecosystem is.",
        "facts": [
            "Voyager 1 took the photograph from 3.7 billion miles (40.5 AU) away.",
            "The sunbeam Earth sits in is an optical artifact from sunlight scattering in the camera's optics.",
            "Voyager 1 is now the most distant human-made object, traveling in interstellar space."
        ]
    },
    {
        "channel": "cosmos",
        "curator": "Neil deGrasse Tyson • Hayden Planetarium",
        "curator_badge": "🔭 FROM THE WORK OF NEIL DEGRASSE TYSON",
        "title": "We Are Stardust: The Nuclear Alchemy Inside Every Atom",
        "subtitle": "Stellar Nucleosynthesis • How the Cosmos Created Us",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/69/NASA-HS201427a-HubbleUltraDeepField2014-20140603.jpg/1280px-NASA-HS201427a-HubbleUltraDeepField2014-20140603.jpg",
        "read_time": "3 min read",
        "content": """When you look at your hand, every atom of carbon in your skin, the oxygen filling your lungs, the nitrogen in your DNA, and the iron coursing through your red blood cells was not manufactured on Earth.

In the infancy of the universe, the Big Bang produced only hydrogen, helium, and trace amounts of lithium. There was not a single atom of carbon, oxygen, calcium, or gold anywhere in the cosmos. These elements required cosmic pressure cookers.

For billions of years, massive first-generation stars fused hydrogen into helium, helium into carbon, carbon into oxygen, all the way down to iron in their blazing cores. When these titanic stars exhausted their nuclear fuel, they collapsed and detonated as supernovae—cataclysmic explosions that blasted these enriched elements deep into the interstellar medium.

Over billions of years, those recycled stellar ashes condensed under gravity into a molecular cloud that formed our Sun, the planets, and eventually, us. Neil deGrasse Tyson often makes the point that we are not simply in the universe: we are part of it, born from it, and now able to work out where we came from.""",
        "source_url": "https://en.wikipedia.org/wiki/Stellar_nucleosynthesis",
        "key_takeaway": "Universal Oneness: The iron in your blood and the calcium in your bones were literally forged inside the hearts of exploding stars billions of years ago. You are the universe waking up and observing itself.",
        "facts": [
            "Every atom of gold in human jewelry was produced during the violent collision of neutron stars.",
            "Over 99% of your body mass is made up of elements forged inside stellar furnaces.",
            "First mathematically proven by Fred Hoyle, Margaret Burbidge, Geoffrey Burbidge, and William Fowler in 1957."
        ]
    },
    {
        "channel": "cosmos",
        "curator": "Stephen Hawking • A Brief History of Time",
        "curator_badge": "⚛️ FROM THE WORK OF STEPHEN HAWKING",
        "title": "Hawking Radiation: Why Black Holes Aren't Completely Black",
        "subtitle": "Quantum Field Theory meets General Relativity",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4f/Black_hole_-_Messier_87_crop_max_res.jpg/1280px-Black_hole_-_Messier_87_crop_max_res.jpg",
        "read_time": "3 min read",
        "content": """For over a century, classical physics decreed that nothing—not even light itself—could ever escape the crushing gravitational grasp of a black hole's event horizon. A black hole was thought to be an eternal cosmic cul-de-sac.

In 1974, Stephen Hawking combined the laws of quantum mechanics with Einstein's general relativity and uncovered a startling paradox that revolutionized theoretical physics.

According to quantum field theory, the vacuum of empty space is not empty at all; it is a roiling quantum foam where pairs of virtual particles (a particle and an anti-particle) constantly pop into existence, collide, and annihilate each other in fractions of a second.

Hawking calculated what happens when this quantum fluctuation occurs directly on the razor-thin boundary of a black hole's event horizon: before the particle pair can annihilate, one particle is dragged inward past the point of no return, while the other particle escapes into outer space as real thermal radiation.

Because the escaping particle carries away positive energy, by the law of conservation of energy, the black hole loses an equivalent amount of mass. Over astronomical timescales, black holes slowly lose mass, evaporate, and eventually disappear in a final flash of gamma radiation.""",
        "source_url": "https://en.wikipedia.org/wiki/Hawking_radiation",
        "key_takeaway": "Quantum Reality: Even empty nothingness is teeming with quantum potential. The greatest breakthroughs in science occur at the intersection where two seemingly incompatible theories (Gravity and Quantum Mechanics) collide.",
        "facts": [
            "A black hole with the mass of our Sun would take 10^67 years to completely evaporate.",
            "The Event Horizon Telescope produced the first direct visual image of a black hole (M87*) in 2019.",
            "Hawking requested that the formula for Hawking radiation temperature (T = ħc³ / 8πGMk) be engraved on his tombstone in Westminster Abbey."
        ]
    },

    # =========================================================================
    # CHANNEL: ATTENBOROUGH & WILDLIFE
    # =========================================================================
    {
        "channel": "wildlife",
        "curator": "David Attenborough • BBC Planet Earth",
        "curator_badge": "🦁 FROM THE WORK OF DAVID ATTENBOROUGH",
        "title": "Cordyceps: Nature's Mind-Controlling Forest Puppet Master",
        "subtitle": "Ophiocordyceps unilateralis • Tropical Rainforest Canopies",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/8/85/Ophiocordyceps_unilateralis.png",
        "read_time": "3 min read",
        "content": """Deep in the humid tropical rainforests of South America, Sir David Attenborough and the BBC Planet Earth team documented one of biology's most unsettling and intricate evolutionary phenomena: the parasitic zombie-ant fungus.

When a microscopic spore of the Ophiocordyceps fungus lands on a foraging carpenter ant, it does not immediately kill its host. Instead, it chemically drills through the ant's exoskeleton and begins growing a fungal mycelium network through the ant's hemolymph (blood).

What happens next is pure evolutionary horror: rather than attacking the brain directly, the fungal cells physically encircle the ant's muscle fibers and sever communication between the brain and limbs. The fungus effectively hijacks the ant's motor control like a puppet master pulling strings.

The infected ant is compelled to abandon its colony, climb exactly 25 centimeters above the forest floor (where temperature and humidity are mathematically optimal for fungal reproduction), and sink its mandibles into the underside vein of a leaf in a 'death grip.' Once locked in place, the ant dies, and a fruiting fungal horn bursts outward through the back of its skull, raining spores down onto the ant trails below to begin the cycle anew.""",
        "source_url": "https://en.wikipedia.org/wiki/Ophiocordyceps_unilateralis",
        "key_takeaway": "Evolutionary Co-adaptation: Natural selection operates not just on physical armor and speed, but on the molecular hijacking of neural and behavioral systems across different kingdoms of life.",
        "facts": [
            "Ant colonies recognize the danger: worker ants will violently exile any sibling showing early signs of infection.",
            "Each species of Cordyceps has evolved to target only one specific insect species, maintaining ecosystem balance.",
            "Fossil evidence shows this fungal manipulation behavior has existed unchanged for over 48 million years."
        ]
    },
    {
        "channel": "wildlife",
        "curator": "Jane Goodall • The Jane Goodall Institute",
        "curator_badge": "🌿 FROM THE WORK OF JANE GOODALL",
        "title": "The Breakthrough at Gombe: Redefining What It Means to Be Human",
        "subtitle": "Chimpanzee Tool-Making • Gombe Stream, Tanzania",
        "image_url": "https://thumb.wikimedia.org/wikipedia/commons/thumb/0/0b/Chimpanzee_Gombe_Tanzania.jpg/1280px-Chimpanzee_Gombe_Tanzania.jpg",
        "read_time": "3 min read",
        "content": """In October 1960, a 26-year-old Jane Goodall was sitting quietly among the steep forested slopes of Gombe, Tanzania. For months, the wild chimpanzees had fled from her presence, but on this morning, a male chimpanzee she named David Greybeard allowed her to observe him.

Goodall watched in disbelief as David Greybeard approached a termite mound. He picked a stiff twig, stripped off the side leaves to create a smooth rod, gently pushed it into an underground termite tunnel, waited a moment, and pulled it out coated with clinging soldier termites to eat.

At the time, western anthropology and biology universally defined humanity as 'Man the Tool-Maker'—believing tool fabrication was the singular intellectual Rubicon separating humans from all other animals.

When Goodall telegraphed her mentor, the famed paleoanthropologist Louis Leakey, he sent back the historic reply that transformed modern science:

"Now we must redefine 'tool', redefine 'man', or accept chimpanzees as humans."

Goodall's patient observations proved that animals experience empathy, sorrow, culture, tactical deception, and complex emotional bonds—shattering human exceptionalism forever.""",
        "source_url": "https://en.wikipedia.org/wiki/Jane_Goodall",
        "key_takeaway": "Humility in Nature: The intellectual boundary between humans and other animals is a continuum, not a chasm. Empathy and patient observation reveal truths that rigid dogma cannot see.",
        "facts": [
            "Chimpanzees share roughly 98.8% of their functional DNA sequence with Homo sapiens.",
            "Chimpanzee groups possess distinct cultural traditions passed down across generations.",
            "Goodall was the first researcher to assign names to study subjects rather than impersonal numbers."
        ]
    },
    {
        "channel": "wildlife",
        "curator": "David Attenborough • Blue Planet II",
        "curator_badge": "🌊 FROM THE WORK OF DAVID ATTENBOROUGH",
        "title": "The Mimic Octopus: The Ocean's Ultimate Shape-Shifter",
        "subtitle": "Thaumoctopus mimicus • Coral Reefs of Indonesia",
        "image_url": "https://thumb.wikimedia.org/wikipedia/commons/thumb/b/b3/Mimic_octopus_%28Thaumoctopus_mimicus%29_%2841607220955%29.jpg/1280px-Mimic_octopus_%28Thaumoctopus_mimicus%29_%2841607220955%29.jpg",
        "read_time": "3 min read",
        "content": """Discovered in 1998 off the coast of Sulawesi, Indonesia, the Mimic Octopus elevated animal camouflage into tactical biological impersonation.

While many cephalopods match the color and texture of surrounding sand and rocks, the mimic octopus actively changes its physical shape, swimming locomotion, and behavioral posture to impersonate at least 15 different venomous marine predators.

When threatened by damselfish, the octopus buries six of its arms in the sand and stretches the remaining two arms outward in opposite directions, undulating them with yellow-and-black bands to look identically like a venomous banded sea snake (a predator that hunts damselfish).

When swimming openly across exposed sandy flats, it flattens its body into an elliptical disc, trailing its arms behind it to mimic a toxic flatfish or lionfish with venomous spines. Scientists have confirmed that the octopus does not choose these impersonations randomly; it identifies the specific predator threatening it and selects the exact toxic creature that preys upon that attacker.""",
        "source_url": "https://en.wikipedia.org/wiki/Mimic_octopus",
        "key_takeaway": "Adaptive Intelligence: True mastery is not about brute strength; it is about acute situational awareness and the ability to adapt your form to overcome immediate environmental challenges.",
        "facts": [
            "Capable of impersonating sea snakes, lionfish, flatfish, stingrays, and brittle stars.",
            "Uses chromatophores, iridophores, and leucophores in its skin to change colors in milliseconds.",
            "Lives in murky river estuaries and volcanic sand beds where hiding spots are nonexistent."
        ]
    },

    # =========================================================================
    # CHANNEL: FEYNMAN & MASTER THINKERS
    # =========================================================================
    {
        "channel": "thinkers",
        "curator": "Richard Feynman • Nobel Laureate in Physics",
        "curator_badge": "💡 FROM THE WORK OF RICHARD FEYNMAN",
        "title": "The Ode to a Flower: The Dual Beauty of Science and Art",
        "subtitle": "The Pleasure of Finding Things Out • BBC Horizon, 1981",
        "image_url": "https://thumb.wikimedia.org/wikipedia/commons/thumb/0/06/Richard_Feynman_1959.png/1280px-Richard_Feynman_1959.png",
        "read_time": "3 min read",
        "content": """Richard Feynman once recounted a disagreement with an artist friend. The friend would hold up a flower, admire it, and argue that a scientist, by taking it apart, turns it into "a dull thing."

Feynman's answer was that science takes nothing away. He could still see the flower the way the artist did, but he could also picture the cells inside it, the chemistry at work, and the fact that its colours evolved to attract insects, which raises the question of whether insects have a sense of beauty too. As he put it, the knowledge "only adds to the excitement, the mystery and the awe of a flower.\"""",
        "source_url": "https://en.wikipedia.org/wiki/Richard_Feynman",
        "key_takeaway": "Deeper Appreciation: Understanding how nature works does not strip the world of magic; it reveals an infinitely richer, deeper tapestry of wonder that superficial perception misses.",
        "facts": [
            "Feynman won the 1965 Nobel Prize in Physics for Quantum Electrodynamics (QED).",
            "Pioneered the famous Feynman Technique: you don't truly understand something unless you can explain it simply to a child.",
            "Played the bongo drums and loved deciphering Mayan hieroglyphics in his spare time."
        ]
    },
    {
        "channel": "thinkers",
        "curator": "Albert Einstein • Theory of Relativity",
        "curator_badge": "🧠 FROM THE WORK OF ALBERT EINSTEIN",
        "title": "The Happiest Thought: Gravity as Warped Spacetime",
        "subtitle": "The 1907 Bern Patent Office Thought Experiment",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/d/d3/Albert_Einstein_Head.jpg/1280px-Albert_Einstein_Head.jpg",
        "read_time": "3 min read",
        "content": """In 1907, while sitting in his chair at the Swiss Patent Office in Bern, Albert Einstein experienced what he would forever refer to as 'the happiest thought of my life.'

He asked himself a deceptively simple question: What would happen to a person who stepped off the roof of a house into free fall?

Einstein realized that for the duration of the fall, the person would feel completely weightless. If they let go of an apple or a coin, it would float alongside them in stationary suspension. To the falling person, gravity had effectively ceased to exist.

This insight led directly to the Principle of Equivalence: the physical effects of gravitational attraction are indistinguishable from mechanical acceleration.

From this single seed, Einstein deduced that gravity is not a mysterious invisible force pulling across empty space (as Isaac Newton believed). Instead, mass and energy physically warp and curve the fabric of four-dimensional spacetime around them—like a heavy bowling ball resting on a stretched rubber sheet. When the Earth orbits the Sun, it is not being 'pulled'; it is simply rolling along the straightest possible path (a geodesic) through the curved geometry created by the Sun's mass.""",
        "source_url": "https://en.wikipedia.org/wiki/Equivalence_principle",
        "key_takeaway": "The Power of Thought Experiments: Groundbreaking revolutions rarely start with expensive laboratory equipment; they begin by asking simple, courageous questions about everyday reality.",
        "facts": [
            "Confirmed empirically during the 1919 solar eclipse when Arthur Eddington observed starlight bending around the Sun.",
            "Predicted gravitational time dilation: clocks on GPS satellites run 38 microseconds faster per day than clocks on Earth.",
            "Directly predicted gravitational waves, which were first detected 100 years later by LIGO in 2015."
        ]
    },
    {
        "channel": "thinkers",
        "curator": "Walter Isaacson • The Polymath Life",
        "curator_badge": "🎨 FROM THE WORK OF WALTER ISAACSON",
        "title": "Leonardo da Vinci: The Superpower of Insatiable Curiosity",
        "subtitle": "Why You Should Observe the Tongue of a Woodpecker",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/b/ba/Leonardo_self.jpg/1280px-Leonardo_self.jpg",
        "read_time": "3 min read",
        "content": """Leonardo da Vinci is widely celebrated as the painter of the Mona Lisa and The Last Supper. But art was merely one modest facet of his mind.

In Leonardo's private notebook from the early 1500s, biographer Walter Isaacson discovered his weekly to-do list. It did not contain errands or painting commissions; it contained pure, unrestrained curiosity:

- "Measure the sun promised me by Maestro Giovanni."
- "Draw Milan and its suburbs."
- "Find a master of hydraulics and ask how to repair a lock."
- "Describe the tongue of a woodpecker."

Why on Earth would an artist in Renaissance Italy need to know what the tongue of a woodpecker looks like? There was no financial profit in it; it solved no urgent engineering crisis. Leonardo investigated it simply because he wanted to know how reality was built.

(It turns out a woodpecker's tongue is three times longer than its beak, wraps completely around the bird's skull, and cushions its brain against 1,000 Gs of impact when hammering into tree bark).

Leonardo's true genius was not superhuman intellect—it was that he never outgrew the childhood instinct to ask 'Why?'""",
        "source_url": "https://en.wikipedia.org/wiki/Leonardo_da_Vinci",
        "key_takeaway": "Aimless Curiosity as a Superpower: The most innovative ideas occur at the crossroads where science, engineering, art, and nature meet. Never stop asking questions that have no obvious financial utility.",
        "facts": [
            "Leonardo filled over 7,200 surviving pages of notebooks with mirrored left-handed script.",
            "Discovered how heart valves work by pumping water containing grass seeds through glass models.",
            "Designed flying machines, armored vehicles, and concentrated solar power centuries ahead of his time."
        ]
    },

    # =========================================================================
    # CHANNEL: TIMELESS WISDOM & CIVILIZATION
    # =========================================================================
    {
        "channel": "wisdom",
        "curator": "Marcus Aurelius • Meditations",
        "curator_badge": "🏛️ FROM THE WORK OF MARCUS AURELIUS",
        "title": "The View from Above: The Roman Emperor's Antidote to Anxiety",
        "subtitle": "Stoic Meditations written on the Danube Frontier",
        "image_url": "https://thumb.wikimedia.org/wikipedia/commons/thumb/3/3f/Marcus_Aurelius_Glyptothek_Munich.jpg/1280px-Marcus_Aurelius_Glyptothek_Munich.jpg",
        "read_time": "3 min read",
        "content": """At the height of the Roman Empire in the 2nd century AD, Marcus Aurelius was the absolute ruler of the known Mediterranean world. He commanded titanic legions, ruled over 50 million subjects, and faced betrayal, economic turmoil, and a devastating plague.

Yet every night by candlelight in his military camp tent along the freezing Danube River, he opened his personal journal—not to issue decrees, but to lecture himself on humility, discipline, and peace of mind.

One of his most enduring mental exercises is 'The View from Above':

"Look round at the courses of the stars, as if thou wert going along with them; and constantly consider the changes of the elements into one another; for such thoughts purge away the filth of the terrene life." (Meditations 7.47, trans. George Long)

Marcus reminded himself that what seems monumental in the panic of the present moment shrinks to a harmless speck when viewed from the vantage of the cosmos and the river of deep time.""",
        "source_url": "https://en.wikipedia.org/wiki/Marcus_Aurelius",
        "key_takeaway": "Dichotomy of Control: You have power over your mind, not outside events. Realize this, and you will find indestructible strength.",
        "facts": [
            "His private journal, Meditations, was never intended for publication and was titled 'To Himself'.",
            "Reigned from 161 to 180 AD as the last of the 'Five Good Emperors' of Rome.",
            "Faced the devastating Antonine Plague while leading frontline military campaigns."
        ]
    },
    {
        "channel": "wisdom",
        "curator": "Yuval Noah Harari • Sapiens",
        "curator_badge": "📚 FROM THE WORK OF YUVAL NOAH HARARI",
        "title": "The Fiction Machine: Why Humans Rule the Planet",
        "subtitle": "The Cognitive Revolution • 70,000 Years Ago",
        "image_url": "https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c0/Paintings_from_the_Chauvet_cave_%28museum_replica%29.jpg/1280px-Paintings_from_the_Chauvet_cave_%28museum_replica%29.jpg",
        "read_time": "3 min read",
        "content": """Seventy thousand years ago, Homo sapiens were unremarkable apes living in a corner of East Africa. We were not the strongest, largest, or fastest animals on the savanna. Neanderthals were more muscular, mammoths were vastly larger, and lions were far deadlier.

How did this physically fragile creature come to dominate every continent, build cities, and travel to the Moon?

In his masterpiece Sapiens, historian Yuval Noah Harari explains that human dominance rests on a single unique psychological capability: the ability to create and collectively believe in shared fictions.

Any animal can communicate physical reality: a monkey can shriek 'Careful! A leopard!' to alert its troop. But only Homo sapiens can say: 'The spirit of the mountain watches over us. If we cooperate, our crops will flourish.'

Shared fictions—religions, nations, human rights, money, and corporations—allow millions of complete strangers to cooperate toward common goals. You cannot convince a chimpanzee to give you its banana by promising that after it dies, it will receive infinite bananas in chimpanzee heaven. Only humans can coordinate flexible cooperation across millions of individuals based on conceptual ideas.""",
        "source_url": "https://en.wikipedia.org/wiki/Sapiens:_A_Brief_History_of_Humankind",
        "key_takeaway": "The Architecture of Cooperation: The most potent forces shaping human history are not physical laws, but the collective narratives, shared beliefs, and institutional fictions that we choose to believe together.",
        "facts": [
            "Homo sapiens coexisted alongside at least five other human species (including Neanderthals and Denisovans).",
            "The Cognitive Revolution between 70,000 and 30,000 years ago enabled abstract thought and symbolic art.",
            "Paper currency has value solely because billions of people share mutual trust in the institutional narrative behind it."
        ]
    },
    {
        "channel": "wisdom",
        "curator": "Carl Sagan & Ann Druyan • Voyager Team",
        "curator_badge": "🛸 FROM THE VOYAGER GOLDEN RECORD",
        "title": "The Golden Record: Humanity's Message in a Cosmic Bottle",
        "subtitle": "Voyager 1 & 2 • Traversing the Galactic Sea for Billions of Years",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/56/The_Sounds_of_Earth_Record_Cover_-_GPN-2000-001978.jpg/1280px-The_Sounds_of_Earth_Record_Cover_-_GPN-2000-001978.jpg",
        "read_time": "3 min read",
        "content": """In 1977, as NASA prepared to launch the twin Voyager probes to explore the outer solar system, a team led by Carl Sagan and Ann Druyan was tasked with an extraordinary mission: creating an artifact to represent all of Earth and human civilization to whatever extraterrestrial intelligence might discover it millions of years in the future.

The result was the Golden Record: a 12-inch gold-plated copper phonograph disc encased in an aluminum protective jacket electroplated with ultra-pure uranium-238 (to serve as a radioactive clock allowing finders to calculate its launch date).

Etched into the grooves are greetings in 55 human languages (starting with ancient Akkadian), natural sounds of thunderstorms, surf, bird song, and whale calls; 116 scientific and cultural photographs encoded as audio analog signals; and 90 minutes of humanity's finest music, from Bach and Beethoven to Blind Willie Johnson and Chuck Berry.

As President Jimmy Carter inscribed in the official message:

"This is a present from a small distant world, a token of our sounds, our science, our images, our music, our thoughts, and our feelings. We are attempting to survive our time so we may live into yours.\"""",
        "source_url": "https://en.wikipedia.org/wiki/Voyager_Golden_Record",
        "key_takeaway": "The Monument to Hope: The Voyager Golden Record will outlast the pyramids, outlast the oceans, and outlast our Sun. Long after Earth is gone, human music and greetings will drift peacefully through the silence of the Milky Way.",
        "facts": [
            "The cover includes diagrammatic instructions showing how to construct a player and read the tracks.",
            "Uranium-238 has a half-life of 4.468 billion years, providing an atomic clock for deep cosmic time.",
            "Both Golden Records will drift through the Milky Way galaxy for billions of years without decomposing."
        ]
    }
]

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "curated_stories.json"), "w", encoding="utf-8") as f:
    json.dump(stories, f, indent=2)

print(f"Successfully populated {len(stories)} master educational stories.")

more_stories = [
    # --- MORE COSMOS ---
    {
        "channel": "cosmos",
        "curator": "Kip Thorne • Nobel Laureate in Gravitational Physics",
        "curator_badge": "🌌 FROM THE WORK OF KIP THORNE",
        "title": "Wormholes and Warped Time: The Physics of Interstellar",
        "subtitle": "General Relativity & Gravitational Time Dilation",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5e/BH_LMC.png/1280px-BH_LMC.png",
        "read_time": "3 min read",
        "content": """When theoretical physicist Kip Thorne served as scientific advisor for Christopher Nolan's film Interstellar, he laid down one non-negotiable rule: nothing in the story could violate established laws of physics or plausible scientific extrapolations.

The most mind-bending reality explored was gravitational time dilation near Gargantua, a supermassive black hole rotating at 99.8% the speed of light.

Einstein's general relativity dictates that the deeper you descend into a gravitational well, the slower time ticks relative to an outside observer. Near a supermassive spinning black hole, spacetime is not merely bent—it is dragged around in a vortex known as 'frame-dragging' (the Lense-Thirring effect).

On a planet orbiting in the ergonomic safe zone near the event horizon, gravity is so immense that one hour spent on the surface equals seven years back on Earth. This is not a psychological illusion or sci-fi trick; it is an undeniable geometric property of the universe. Atomic clocks placed at different elevations on Earth routinely confirm that time flows measurably slower at sea level than on mountain peaks.""",
        "source_url": "https://en.wikipedia.org/wiki/Gravitational_time_dilation",
        "key_takeaway": "Time is Not Absolute: Time is an elastic dimension intertwined with space. Gravity literally bends and slows the ticking of time itself.",
        "facts": [
            "Kip Thorne shared the 2017 Nobel Prize in Physics for the detection of gravitational waves.",
            "The computer rendering of Gargantua required equations so precise that it produced new astrophysical discoveries about gravitational lensing.",
            "GPS satellites must correct for general relativistic time dilation by 45 microseconds every single day."
        ]
    },
    {
        "channel": "cosmos",
        "curator": "Vera Rubin • Pioneer of Dark Matter",
        "curator_badge": "🔭 FROM THE WORK OF VERA RUBIN",
        "title": "The Invisible 85%: How Vera Rubin Discovered Dark Matter",
        "subtitle": "Galactic Rotation Curves • The Missing Mass of the Universe",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/00/Crab_Nebula.jpg/1280px-Crab_Nebula.jpg",
        "read_time": "3 min read",
        "content": """In the late 1960s and 1970s, astronomer Vera Rubin sat in the freezing darkness of observatories measuring the rotational velocity of gas clouds and stars in distant spiral galaxies.

According to Newtonian mechanics and Kepler's laws, stars at the outer fringes of a spinning galaxy should move much slower than stars near the bright, dense center—exactly like planets in our solar system, where Pluto crawls at one-tenth the speed of Mercury.

When Rubin analyzed the spectroscopic data, she discovered something impossible: stars at the extreme edges of spiral galaxies were orbiting just as fast as stars in the core.

By all known laws of gravity, these outer stars were traveling at such blistering speeds that the galaxies should have flown apart, flinging their stars into the intergalactic void. Yet the galaxies held together tightly.

Rubin realized that the visible stars, dust, and gas represented only a tiny fraction of the galaxy's true mass. Surrounding every galaxy is an enormous, invisible halo of matter that does not absorb, reflect, or emit any light, yet exerts immense gravitational pull: Dark Matter. Today, we know that dark matter makes up roughly 85% of all matter in the universe.""",
        "source_url": "https://en.wikipedia.org/wiki/Vera_Rubin",
        "key_takeaway": "The Limits of Human Perception: The visible universe—every star, planet, galaxy, and tree—accounts for less than 5% of the total cosmic recipe. The universe is overwhelmingly composed of substances human senses cannot detect directly.",
        "facts": [
            "Rubin examined over 60 spiral galaxies, proving the flat rotation curve anomaly was universal.",
            "The Vera C. Rubin Observatory in Chile was named in her honor to survey the deep southern sky.",
            "Dark matter has never been directly detected in a particle collider, remaining physics' greatest unsolved mystery."
        ]
    },

    # --- MORE WILDLIFE ---
    {
        "channel": "wildlife",
        "curator": "Rachel Carson • Silent Spring",
        "curator_badge": "🌱 FROM THE WORK OF RACHEL CARSON",
        "title": "The Web of Life: The Hidden Symphony of the Soil",
        "subtitle": "Mycorrhizal Fungal Networks • The Underground Internet of Trees",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/d/de/Redwood_National_Park%2C_fog_in_the_forest.jpg",
        "read_time": "3 min read",
        "content": """For centuries, conventional biology viewed forests as ruthless battlegrounds where individual trees competed selfishly for sunlight, soil nutrients, and water.

Ecological research pioneered by Rachel Carson's legacy and modern forest ecologists like Suzanne Simard revealed that a forest is not a collection of isolated individuals; it is a collaborative, communicative superorganism.

Underneath the forest floor lies the 'Wood Wide Web'—a dense subterranean network of microscopic fungal threads called mycorrhizae that physically connect the root systems of different trees, often across different species.

Through these fungal pipelines, older 'Mother Trees' actively detect when younger saplings shaded in the understory are starving for carbon, pumping life-saving sugars and nitrogen directly to their roots. When an insect pest attacks a fir tree, that tree sends chemical and electrical warning signals through the fungal network to neighboring birch trees, allowing them to preemptively synthesize toxic defensive tannins before the beetles arrive.""",
        "source_url": "https://en.wikipedia.org/wiki/Mycorrhizal_network",
        "key_takeaway": "Mutualism over Competition: Nature's most enduring and resilient ecosystems survive not through ruthless selfishness, but through deeply interconnected networks of mutual aid and resource sharing.",
        "facts": [
            "A single teaspoon of healthy forest soil contains miles of fungal mycelium threads.",
            "Dying trees dump their remaining carbon reserves into the network to nourish their neighbors.",
            "Trees recognize their own genetic kin through the network, sharing more nutrients with their offspring."
        ]
    },
    {
        "channel": "wildlife",
        "curator": "E.O. Wilson • The Father of Biodiversity",
        "curator_badge": "🐜 FROM THE WORK OF E.O. WILSON",
        "title": "The Superorganism: How Ants Engineered Civilization 50 Million Years Ago",
        "subtitle": "Leafcutter Ants & Agriculture • Atta cephalotes",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/0/08/Atta.cephalotes.3.jpg",
        "read_time": "3 min read",
        "content": """Roughly 10,000 years ago, human hunter-gatherers developed agriculture in the Fertile Crescent, founding modern human civilization.

Yet 50 million years before the first human walked upright, leafcutter ants (Atta) had already perfected industrial-scale farming, climate-controlled subterranean cities, and advanced pharmaceutical microbiology.

A single leafcutter ant colony can house up to 8 million individuals in an underground labyrinth spanning 30 feet wide and 20 feet deep. Contrary to popular belief, leafcutter ants do not eat the foliage they harvest. Worker ants hike hundreds of meters to slice leaves, carry them home, and chew them into an organic mulch.

Deep underground in sterile farming chambers, they seed this mulch with a specialized white cultivar fungus (Leucocoprini). The ants farm and weed this fungus exclusively, which feeds the entire colony.

To protect their crops from parasitic micro-molds, the ants cultivate symbiotic bacteria (Pseudonocardia) on their own chests that produce custom organic antibiotics—effectively inventing antibiotic medicine millions of years before Alexander Fleming.""",
        "source_url": "https://en.wikipedia.org/wiki/Leafcutter_ant",
        "key_takeaway": "Emergent Collective Intelligence: Complex global problems can be solved through distributed communication and division of labor, where simple individual rules yield extraordinary collective genius.",
        "facts": [
            "Leafcutter colonies move dozens of tons of soil, turning more earth than any non-human animal in the Americas.",
            "Queens can live for over 15 to 20 years, laying over 150 million eggs in a lifetime.",
            "Worker ants have distinct castes, ranging from microscopic nurses to massive armored soldiers."
        ]
    },

    # --- MORE THINKERS ---
    {
        "channel": "thinkers",
        "curator": "Marie Curie • Double Nobel Laureate",
        "curator_badge": "⚡ FROM THE WORK OF MARIE CURIE",
        "title": "The Courage of Discovery: Unlocking the Heart of the Atom",
        "subtitle": "The Discovery of Radium & Radioactivity",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c8/Marie_Curie_c._1920s.jpg/1280px-Marie_Curie_c._1920s.jpg",
        "read_time": "3 min read",
        "content": """In a drafty, unheated wooden shed in Paris with no floorboards and water leaking through the glass roof, Marie Curie and her husband Pierre embarked on one of the most grueling physical and intellectual quests in scientific history.

Working with tons of pitchblende—an industrial waste byproduct from uranium mines—Marie manually stirred boiling cauldrons of toxic minerals with an iron rod almost as tall as herself, grinding and chemically separating compounds day after day for four relentless years.

She was tracking an invisible, unexplained force that emitted energetic rays without any chemical reaction or external excitation. Marie coined the word 'Radioactivity.'

In 1898, after purifying deciliters of sludge from hundreds of kilograms of ore, she isolated a few milligrams of a new element that glowed in the dark with an ethereal, pale-blue light: Radium.

Her discovery proved that atoms were not immutable, solid billiard balls as classical science assumed; atoms had internal machinery that could spontaneously disintegrate and release incomprehensible amounts of nuclear energy. A line often attributed to her sums up that spirit: "Nothing in life is to be feared, it is only to be understood.\"""",
        "source_url": "https://en.wikipedia.org/wiki/Marie_Curie",
        "key_takeaway": "Fearless Persistence: Transformative breakthroughs demand the courage to explore the unknown, even when tools are primitive and the prevailing consensus doubts your premise.",
        "facts": [
            "The only person in history to win Nobel Prizes in two distinct scientific disciplines (Physics in 1903, Chemistry in 1911).",
            "Refused to patent the radium-isolation process so that doctors worldwide could freely use it to treat cancer.",
            "Her laboratory notebooks remain so radioactive that they are stored in lead-lined boxes and require protective gear to read."
        ]
    },
    {
        "channel": "thinkers",
        "curator": "Charles Darwin • On the Origin of Species",
        "curator_badge": "🐢 FROM THE WORK OF CHARLES DARWIN",
        "title": "The Tangled Bank: The Grandeur of Evolution by Natural Selection",
        "subtitle": "From So Simple a Beginning Endless Forms Most Beautiful",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/2e/Charles_Darwin_seated_crop.jpg/1280px-Charles_Darwin_seated_crop.jpg",
        "read_time": "3 min read",
        "content": """In 1831, a 22-year-old Charles Darwin boarded the HMS Beagle on a five-year voyage around the globe. In the volcanic isolation of the Galápagos Islands, he noticed subtle variations among mockingbirds, finches, and giant tortoises across different islands.

Upon returning to England, Darwin spent over two decades meticulously dissecting barnacles, breeding pigeons, and cross-pollinating orchids before publishing the single most unifying idea in the history of life sciences: Evolution by Natural Selection.

Darwin realized three undeniable truths:
1. Organisms vary in heritable traits.
2. More offspring are produced than can survive on limited resources.
3. Those variants best suited to their local environment survive and reproduce more successfully, gradually altering the population over deep time.

No conscious creator or supernatural force was required; the blind, relentless pressure of survival and differential reproduction over hundreds of millions of years naturally sculpted fins into limbs, scales into feathers, and primitive nerve clusters into the human brain capable of pondering its own origin.""",
        "source_url": "https://en.wikipedia.org/wiki/On_the_Origin_of_Species",
        "key_takeaway": "Simplicity Generating Complexity: Exceedingly simple, mechanical rules (heredity, variation, selection) operating over vast spans of time can produce an infinity of intricate, breathtaking beauty.",
        "facts": [
            "Darwin delayed publishing for 20 years, fearing the social and religious backlash.",
            "Alfred Russel Wallace independently arrived at the exact same theory of natural selection in 1858.",
            "Concluded his masterpiece with the famous line: 'From so simple a beginning endless forms most beautiful and most wonderful have been, and are being, evolved.'"
        ]
    },

    # --- MORE TIMELESS WISDOM ---
    {
        "channel": "wisdom",
        "curator": "Seneca • On the Shortness of Life",
        "curator_badge": "🏛️ FROM THE WORK OF SENECA",
        "title": "On the Shortness of Life: Why We Waste Our Only Wealth",
        "subtitle": "De Brevitate Vitae • Ancient Roman Philosophy",
        "image_url": "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1e/Bust_of_Pseudo-Seneca_MET_DP359039.jpg/1280px-Bust_of_Pseudo-Seneca_MET_DP359039.jpg",
        "read_time": "3 min read",
        "content": """Nearly two thousand years ago, Roman philosopher Lucius Annaeus Seneca addressed a complaint that humans have voiced since the dawn of consciousness: 'Life is too short.'

Seneca delivered a sharp, uncompromising rebuttal in his essay On the Shortness of Life:

"It is not that we have a short space of time, but that we waste much of it."

Seneca observed that humans are obsessively protective of their money and physical property; if someone tries to seize your house or coins, you take up arms to defend it. Yet when it comes to our time—the only finite, non-recoverable asset we truly possess—we surrender it freely to trivia, obligations we despise, flattering vanity, and endless procrastination.

We live as if we are destined to live forever, endlessly postponing the art of living until some future retirement that may never arrive. True abundance of time belongs only to those who dedicate their hours to wisdom, deep learning, and present-moment awareness.""",
        "source_url": "https://en.wikipedia.org/wiki/De_Brevitate_Vitae_(Seneca)",
        "key_takeaway": "Guard Your Time: You can earn back lost money, rebuild lost wealth, and find new friends. You can never recover a single lost second. Treat your attention as your most sacred currency.",
        "facts": [
            "Seneca was a tutor and advisor to Roman Emperor Nero before falling out of favor.",
            "Advocated voluntary discomfort (e.g. eating cheap bread, wearing rough clothes) to eliminate fear of poverty.",
            "His philosophical letters are considered foundational texts of psychological cognitive-behavioral therapy (CBT)."
        ]
    }
]

stories.extend(more_stories)

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "curated_stories.json"), "w", encoding="utf-8") as f:
    json.dump(stories, f, indent=2)

print(f"Total curated master lessons now: {len(stories)}")
