# Import libraries needed for the game
import pygame
import random
import math
import re
import sys
import time

# Set screen size and frames per second
WIDTH = 1280
HEIGHT = 720
FPS = 60

# Set color variables
C_NIGHT = (8, 12, 16)
C_MIST = (30, 40, 50)
C_WOOD_DARK = (20, 12, 8)
C_WOOD_LIGHT = (45, 30, 20)
C_FIRE_CORE = (255, 220, 150)
C_FIRE_MID = (255, 100, 20)
C_FIRE_OUT = (150, 20, 0)
C_MAGIC_CORE = (100, 255, 150)
C_MAGIC_OUT = (10, 80, 40)
C_MAGIC_ANGRY = (255, 50, 50)
C_MAGIC_CRYPTIC = (150, 50, 255)
C_PARCHMENT = (220, 200, 170)
C_INK = (30, 20, 15)

# Initiate Pygame and set up the window
pygame.init()
pygame.display.set_caption("THE WITCH OF THE BLACK PINES")
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# Load fonts for the game text
try:
    FONT_UI = pygame.font.SysFont("Garamond", 24, bold=True)
    FONT_WITCH = pygame.font.SysFont("Garamond", 32, italic=True)
    FONT_HIST = pygame.font.SysFont("Garamond", 20)
except:
    print("fonts failed")
    FONT_UI = pygame.font.Font(None, 28)
    FONT_WITCH = pygame.font.Font(None, 36)
    FONT_HIST = pygame.font.Font(None, 24)

# This is the class for the witch's logic and memory
class WitchBrain:
    def __init__(self):
        # This sets up her memory and emotional variables
        self.memory = {}
        self.history = []
        self.turns = 0
        self.patience = 100
        self.anger = 0
        self.affinity = 0
        self.mood = "neutral"
       
        # This is the dictionary for responses
        self.action_responses = {
            "throw": ["You disturb the quiet with your violence.", "The forest does not flinch at your childish throwing.", "Save your energy. You will need it to run later.", "Throwing stones at the dark only wakes what sleeps within it.", "A weak arm and a blind eye. Typical.", "The object lands, swallowed by the moss. Meaningless."],
            "look": ["Your eyes are open, yet you see nothing.", "The pines stare back. Do you feel them?", "Observation is the first step to madness here.", "Look closer. The shadows are breathing.", "You search for patterns where there is only chaos.", "Do not stare too long into the mist, lest it stare into you."],
            "touch": ["Keep your hands to yourself, flesh-thing.", "To touch the unknown is to invite the rot.", "Heat, cold, rough bark... your senses betray you.", "You leave your oils and filth on ancient things.", "Reach into the fire if you truly wish to feel something.", "My table is not for your clumsy fingers."],
            "leave": ["You may turn your back, but the path is gone.", "Cowardice is a valid survival strategy. Just not here.", "Go then. The wolves are hungry.", "Walk away. The trees will only rearrange themselves.", "I will still be here when you inevitably wander back in circles.", "Fleeing does not erase what you have already heard."],
            "sit": ["Rest your fragile bones. The earth claims them eventually.", "Comfort is an illusion.", "You sit like a king on a throne of dry rot.", "The dirt welcomes your weight. It is eager to pull you under.", "Do not fall asleep. The roots work fast.", "A seated target is easier for the crows to pluck."],
            "listen": ["You hear the wind, but you miss the whispers.", "Silence is loud if you know how to tune your ears.", "Listen to the crackle. The fire is starving.", "The snapping of branches is not the wind. They are getting closer.", "You hear only your own heartbeat, frantic and weak.", "Ears are useless when the mind is deaf."],
            "cry": ["Tears are just saltwater. The forest prefers blood.", "Weep all you want. The mist drinks it all.", "Your sorrow is a pathetic display.", "Crying will not unmake the choices that brought you here.", "The soil is parched. Let them fall.", "A child's reaction to an ancient world."],
            "laugh": ["Your joy sounds like breaking glass in this place.", "Laughter is a luxury you cannot afford right now.", "Are you amused, or simply losing your grip on reality?", "The ravens mock your hollow sounds.", "Smile while you still have teeth to show.", "There is no humor in the black pines. Only irony."],
            "default": ["Your actions mean nothing to the old woods.", "Stop flailing about. Speak, or be silent.", "Such erratic movement. Are you diseased?", "Do not exert yourself. You are already wasting away.", "The mist ignores your physical thrashing.", "I watch you squirm. It is mildly entertaining, but mostly tragic."]
        }

        # This is the dictionary for mood additions
        self.mood_lexicon = {
            "angry": [
                "Your ignorance is a plague. Cease speaking.",
                "I should feed you to the embers right now.",
                "Every word you speak makes the pines want to crush you.",
                "Do not test me, mortal. My sight is clear, but my temper is not.",
                "You babble like a brook that needs to be dammed with stones.",
                "I am moments away from turning your bones into chimes.",
                "Breathe quietly, or I will take the air from your lungs.",
                "Your presence is an insult to the quiet of this grove.",
                "Speak again and I will let the shadows peel you.",
                "I have lived centuries to be annoyed by a speck of dust like you."
            ],
            "cryptic": [
                "The raven flies backwards when the moon is full. Remember that.",
                "Three drops of blood on a white stone... that is your answer.",
                "The shadow of the fern holds more truth than your question.",
                "I see a door made of roots. You do not have the key.",
                "The twelfth moth dies in the lantern. The thirteenth drinks the oil.",
                "A hollow tree rings twice when the dead walk past.",
                "Count the needles on the ground. When you reach a thousand, you will understand.",
                "The water flows uphill when the seer closes her eyes.",
                "Your shadow is detaching itself. Do not look behind you.",
                "The stones are teeth. The moss is the gums. You are standing in the mouth."
            ],
            "calm": [
                "The fire crackles, unbothered. You should learn from it.",
                "Ask your questions. Time moves differently in this grove.",
                "The mist accepts your words. What else weighs on you?",
                "I am listening. The woods are listening.",
                "Your pulse is slowing. The forest is accepting your presence.",
                "Speak freely. The dark is a vault that keeps its secrets.",
                "The embers glow with your words. Continue.",
                "There is peace in the ash. Find it.",
                "We are just two shapes in the night. What is your burden?",
                "The wind dies down to hear your voice. Do not waste the silence."
            ]
        }

        # This is the dictionary for different conversational topics
        self.lexicon = {
            "existential": [
                "You are fertilizer in waiting. Until then, you are permitted to ask foolish questions.",
                "To ask why you are here is to ask why the moss grows on the north side. You simply are.",
                "Real is a fragile word. My words touch your mind, do they not? That is real enough.",
                "The Allfather traded an eye for wisdom, yet you beg for it for free.",
                "You are a ghost driving a meat machine, terrified of the inevitable crash.",
                "Simulation, reality, a dream... the fire still burns you if you touch it.",
                "Gods do not care about the prayers of ants. Why would they care about you?",
                "Your purpose is whatever lie you tell yourself to get out of bed in the morning.",
                "Look at the code of the universe. It is written in decay and rebirth.",
                "You exist because the void hasn't gotten around to swallowing you yet.",
                "Meaning is a human invention. The tree does not ask why it grows.",
                "You are a fleeting thought in the mind of something much older and crueler.",
                "Does the pawn ask the player why it was moved? It just marches to its death.",
                "Your reality is a fragile film over a chasm of absolute nothingness.",
                "Seek not the face of God, for it looks exactly like your own corpse."
            ],
            "emotional": [
                "Sorrow is a heavy cloak. It keeps you warm, but it makes it hard to run.",
                "The threads of affection are woven with blood. Do not pull too hard.",
                "Joy is a fleeting bird. Admire its feathers, but do not cage it.",
                "You seek warmth in others because your own fire has dwindled.",
                "A broken heart is just a muscle failing to pump efficiently.",
                "Loneliness is the natural state. Companionship is merely a temporary distraction.",
                "Do not cry for what is lost. Cry for what you still have to lose.",
                "Love is the bait in the trap of existence.",
                "The happy man is just a fool who hasn't seen the wolf hiding in the brush.",
                "Your pain is a drop in an ocean of suffering. It is unremarkable.",
                "Depression is the mind recognizing the futility of the body's efforts.",
                "Hold onto your grief. Soon, it will be the only thing that remembers you.",
                "You speak of feelings as if the wind cares about the shape of the rock it erodes.",
                "A smile is just baring your teeth to prove you aren't currently biting.",
                "Let the tears salt the earth. Nothing good was growing there anyway."
            ],
            "aggressive": [
                "Death is a quiet river. Do not swim upstream when your boat is broken.",
                "I see the Valkyries hovering, but they are not looking at you.",
                "Blood drawn in anger heals slower than blood drawn in sorrow.",
                "Threats are wind to a mountain. I am the mountain.",
                "You wish to kill? The forest does it better, slower, and without remorse.",
                "Raise your hand to me, and I will turn it into a dead branch.",
                "Your hatred is a small, weak flame. It cannot even warm your own hands.",
                "Violence is the language of the inarticulate. And you are stuttering.",
                "I have watched empires burn. Your petty anger amuses me.",
                "Strike the mist and see if you bruise anything but your own ego.",
                "You are too fragile to be making enemies in the dark.",
                "The grave does not care how hard you fought before you fell into it.",
                "Murder is just hurrying along what time will do anyway.",
                "Insult me again, and I will show you what true fear smells like.",
                "A dog barks loudest when it is terrified of what is in the shadows."
            ],
            "material": [
                "A heavy purse makes for a slow runner when the wolves come.",
                "Gold shines brightest when it reflects the flames of a burning house.",
                "I see silver buried under an oak, but the roots have strangled it.",
                "You chase coins while time steals the blood from your veins.",
                "Wealth is a shield made of paper. The rain of reality will dissolve it.",
                "Rich men taste the same to the worms as the beggars do.",
                "You cannot bribe the ferryman if your eyes are already coins.",
                "Greed is a hole that expands the more you try to fill it.",
                "Your treasures will be dug up by creatures who do not know their value.",
                "A pocket full of gold weighs you down in the swamp of life.",
                "Money buys distractions, but it cannot buy a different ending.",
                "The poorest man is the one who only has wealth.",
                "Silver tarnishes. Gold bends. Only bone endures.",
                "You hoard shiny rocks while the sun burns out. How logical.",
                "I have seen crowns melt into slag. Your bank account is an illusion."
            ],
            "seeking": [
                "The path ahead is fog. Step blindly, and you will find the cliff.",
                "You ask for a lantern, but you have closed your eyes.",
                "Tomorrow is a shadow cast by today. Your shadow looks crippled.",
                "The Norns weave a tangled web. You are but a fly struggling in the silk.",
                "Destiny is a word weak men use to excuse their failures.",
                "I see your future. It involves a lot of dirt and silence.",
                "You seek a guide, but you refuse to walk.",
                "Advice is a cheap gift, usually given by those who cannot use it themselves.",
                "Fate is not written in the stars; it is carved into your bones.",
                "The answer you want is not the answer you need. I will give you neither.",
                "Lost? Good. Those who know where they are going are usually walking to their graves.",
                "Tomorrow will come whether you plan for it or not.",
                "A prophecy is just a guess made by someone with a dramatic voice.",
                "You ask me to light the way, but you are carrying wet wood.",
                "The compass spins wildly here. Trust your gut, even if it leads to ruin."
            ],
            "family": [
                "I see a brother who shares your blood-search. Keep him close before the winter comes.",
                "I see a son named Oliver. He will inherit the ashes of your choices.",
                "A wife is a tether to a world you are slowly drifting away from.",
                "Family is a constellation. One star dies, the shape changes forever.",
                "The bloodline pulls you, a genetic chain dragging you into the past.",
                "Your ancestors watch you, and they are not entirely impressed.",
                "Protect the child. The forest has a fondness for taking what is young.",
                "Marriage is a pact made in the light that must survive the dark.",
                "Fathers and sons are just mirrors reflecting the same flaws across time.",
                "Your brother looks into the same void you do, but he sees a different face.",
                "A mother's protection ends where the deep woods begin.",
                "Sisters weave the same threads but make entirely different tapestries.",
                "Your family tree has roots dipped in blood and leaves made of sorrow.",
                "Do not let the boy wander too close to the edge of the pines.",
                "The hearth is warm, but the chimney lets in the cold whispers."
            ],
            "war": [
                "The mud of the infantry clings to your boots, soldier. 11B is a heavy title.",
                "I smell the gun oil and the heavy 12-gauge magnum shells in your memory.",
                "You have held finishing tools and vapor tech, yet your hands still shake in the dark.",
                "The AR-15 will not stop what hunts you in the spaces between the trees.",
                "A tactical configuration cannot save a mind that is already under siege.",
                "I see the ghost of the infantryman. The army marches on, but you stopped.",
                "Swords rust. Guns jam. The black pines simply wait.",
                "War is a machine that turns young men into ghosts and old men into liars.",
                "You know combat. But you cannot shoot a shadow.",
                "The vapor tech cleaned the steel, but the blood is still in your head.",
                "A shotgun blast is loud, but the silence that follows is deafening.",
                "You were a pawn on a board made of sand. The tide washed the game away.",
                "Armor protects the flesh, but the rot always starts from within.",
                "A warrior in peacetime is a blade slowly dulling in a drawer.",
                "The sound of artillery is nothing compared to the quiet snap of a twig here."
            ],
            "water": [
                "Are you dreaming of a 14-foot ship? Fiberglass will not save you from the depths.",
                "Dual propulsion will only carry you to the center of the storm faster.",
                "The ocean is a hungry mouth. Do not sail a boat you cannot afford to sink.",
                "Water remembers everything it drowns. It is a liquid graveyard.",
                "A ship is just a wooden coffin delaying the inevitable rot.",
                "The waves do not care about your tactical schematics.",
                "To sail is to trust a monster that is currently sleeping.",
                "The river flows one way. Do not exhaust yourself fighting the current.",
                "Your fiberglass vessel is a toy floating on a primordial abyss.",
                "Boats sink, captain. The fish are already waiting for you.",
                "The sea smells of salt and old secrets. Just like blood.",
                "You build a ship to escape the land, only to find the water is worse.",
                "Propulsion is an illusion. The current decides where you wash up.",
                "Beware the deep dark beneath the hull. It has eyes.",
                "Water erodes the hardest stone. Your flesh stands no chance."
            ],
            "earth": [
                "You dug a 50-foot trench to keep the water from your home in the colony.",
                "Pinehurst soil is heavy, isn't it? But you cannot trench the rot out of your own mind.",
                "Corrugated pipe will divert the rain, but it will not wash away your sins.",
                "You build houses of wood and stone, pretending the earth won't swallow them.",
                "The dirt you shovel today will be the dirt shoveled over you tomorrow.",
                "Digging a trench is just practicing for the grave.",
                "The colony offers a facade of safety. The wilderness is always watching.",
                "You shape the landscape, but the landscape is slowly shaping you.",
                "Mud is the mortar of the natural world. It holds the dead together.",
                "You moved into a house, but a house is not a shield against fate.",
                "The earth does not yield; it merely tolerates your temporary digging.",
                "A foundation built on dirt will eventually return to it.",
                "You worry about drainage while your soul is pooling with dark water.",
                "The trench is deep, but the roots go deeper.",
                "Stone cracks. Wood rots. Dirt is eternal."
            ],
            "food": [
                "Blooming spices and straight dough will not feed a starving spirit.",
                "The bread you bake turns to ash in the mouths of ghosts.",
                "Experimental cooking is just alchemy for the mundane.",
                "You prepare meat over a fire, forgetting that you are made of the same substance.",
                "The dough rises, but you will eventually fall.",
                "Hunger is the universe reminding you that you are tethered to a failing vessel.",
                "You season the burger, but the butcher's blade is waiting for us all.",
                "A full stomach makes for a sluggish mind when the hunt begins.",
                "Baking requires patience. Something you sorely lack in the dark.",
                "The yeast consumes to live, just like you. And it dies in the oven.",
                "Food sustains the flesh, but what sustains the phantom?",
                "You seek comfort in the hearth, but the oven's fire is a caged beast.",
                "Eat your fill. The maggots will appreciate a well-fed corpse.",
                "The spices mask the taste of decay, but they do not stop it.",
                "A straight dough method is rigid. The woods demand flexibility."
            ],
            "learning": [
                "You seek security in cyphers and lone stars, studying the digital weave.",
                "Cybersecurity is a modern illusion. Magic is the oldest code.",
                "Python scripts and JSON data... you try to bind the world in brackets.",
                "College is a temple of forgotten ideas. The true lessons are in the blood.",
                "You study the machine, but you ignore the ghost inside it.",
                "Unreal engines and custom logic will not render a way out of here.",
                "Knowledge is a poison if you do not have the wisdom to dilute it.",
                "You read books to escape the fact that your own story is poorly written.",
                "To learn is to realize how deep the pit of your ignorance truly is.",
                "Your degrees are paper shields against a sword of fire.",
                "You program loops, but you are stuck in one yourself.",
                "The lone star shines, but it is dead light from a million years ago.",
                "Security is a myth. The lock only keeps out the honest thieves.",
                "Code is just spells cast by people who forgot how to bleed.",
                "Study the dark. It is the only subject that matters in the end."
            ],
            "journey": [
                "Your blood remembers castles. It pulls you toward the ruins of Rome.",
                "The cold winds of Warsaw call to the ghosts in your genetic memory.",
                "You plan trips to foreign lands to escape the wasteland of your own mind.",
                "Travel is just moving your problems to a different latitude.",
                "The road to Italy is paved with the bones of ancient empires.",
                "Poland holds secrets your brother is trying to unearth.",
                "A flight is just a controlled fall. Do not trust the metal bird.",
                "You wander looking for answers, but the questions are inside you.",
                "Every path leads to the same destination: a quiet hole in the ground.",
                "Rome fell. You will too. Why visit the rubble?",
                "Warsaw was rebuilt from ash. Can you say the same of yourself?",
                "A journey of a thousand miles begins with a foolish delusion.",
                "The scenery changes, but the eyes looking at it are still blind.",
                "You pack bags full of useless artifacts to cross imaginary borders.",
                "Walk far enough and you will eventually meet yourself coming back."
            ],
            "blood": [
                "You test the blood, chasing genetic ghosts through MyTrueAncestry.",
                "The ancient castles hold the echoes of your forefathers' screams.",
                "Your DNA is a map of graves. Stop trying to read it.",
                "History is a butcher's ledger, and your bloodline is on the page.",
                "The past is not a mystery to be solved; it is a weight to be carried.",
                "You look back because you are terrified of looking forward.",
                "Ghosts do not need DNA tests to know who you are.",
                "Your ancestry is a line of survivors who birthed a soft descendant.",
                "The blood remembers the cold stone of the estate. Do you?",
                "Ancient kings and peasants alike fed the same soil.",
                "You are just the latest ghost in a long chain of hauntings.",
                "Blood tells no lies, but it rarely tells the truth you want to hear.",
                "The past is a parasite feeding on your present.",
                "You dig into your genetics and find nothing but old wars.",
                "Leave the dead in their castles. They do not want to be disturbed."
            ],
            "luck": [
                "You send mail and hope for fortune, praying to the rule of equal dignity.",
                "A giveaway is a tax on the desperate. The odds are a cruel master.",
                "Postage paid for a dream that will never be delivered.",
                "Luck is a blind archer, and you are standing in a crowded room.",
                "You gamble with your time, throwing pennies into a bottomless wishing well.",
                "The rules of the game are rigged by entities you cannot see.",
                "Fortune favors the bold, but it absolutely despises you.",
                "You count on chance because your own skill is lacking.",
                "A mail-in entry to salvation. How utterly pathetic.",
                "The only thing you will win is a deeper sense of disappointment.",
                "Risking nothing yields nothing, but risking everything guarantees ruin.",
                "The dice are loaded, the deck is stacked, and the dealer is a demon.",
                "You read the fine print but miss the giant warning signs.",
                "Luck runs out right when the wolves catch your scent.",
                "Dignity is not something you win in a sweepstakes."
            ],
            "magic": [
                "Magic is just science that bleeds. It requires a toll you cannot afford.",
                "You ask for parlor tricks. I deal in the marrow of the earth.",
                "A curse is merely a promise kept by the dark.",
                "Witchcraft is the art of asking the shadows to do your dirty work.",
                "Spells are words spoken with enough conviction to break reality.",
                "You want a potion? Drink the mist and see what happens to your lungs.",
                "A hex is a heavy thing to carry. Are your shoulders broad enough?",
                "The spirits are not your servants. They are your superiors.",
                "Rituals require sacrifice. What piece of yourself will you cut off?",
                "Demons do not bargain; they merely delay their consumption of you.",
                "You seek magic because the mundane world has defeated you.",
                "The incantation is written in the sap of the dying pine.",
                "Do not play with forces that were old when the stars were young.",
                "A true witch does not ride a broom; she rides the nightmares of men.",
                "The spell is already cast. You are just waiting for the final syllable."
            ],
            "nature": [
                "The Black Pines remember every step you take. They are not fond of heavy boots.",
                "The woods do not care for your presence. You are an insect crawling on a giant's back.",
                "Listen to the branches snapping. It is the only warning you will get.",
                "The wolf does not consider itself evil for eating the hare. Morality is a sickness.",
                "The birds stopped singing when you arrived. Take the hint.",
                "Moss grows on the dead. It is already creeping up your legs.",
                "The forest is a single organism, and it is currently trying to expel a parasite.",
                "Leaves fall like tears from a god who has given up.",
                "The beast in the brush smells your fear. It smells like sour milk.",
                "Trees are just cages holding ancient, angry earth spirits.",
                "Nature is a slaughterhouse painted green.",
                "The pine needles are sharp. The roots are greedy.",
                "You walk through the woods like an owner. You are merely prey.",
                "The animals know you are dying. They are just waiting for you to stop moving.",
                "A storm in the forest is just the trees laughing at your shelter."
            ],
            "time": [
                "Time is a predator that never stops hunting.",
                "The clock ticks, hammering nails into your invisible coffin.",
                "An hour here is a year out there. Or perhaps the reverse. Does it matter?",
                "You wait for a 'soon' that will inevitably become a 'never'.",
                "Forever is a word used by people who cannot comprehend a single century.",
                "Age is the rust of the human machine.",
                "The past is a ghost, the future is a void, and the present is an illusion.",
                "Minutes slip through your fingers like bloody water.",
                "You cannot save time. You can only watch it burn.",
                "The hands of the clock are sharp, and they cut deeply.",
                "Every second brings you closer to the absolute zero of the grave.",
                "You are out of time, you just haven't realized the watch is broken.",
                "Eternity is not a blessing. It is the ultimate punishment.",
                "You measure your life in years. The forest measures its life in eons.",
                "Wait long enough and the mountain will become dust. You will be dust much sooner."
            ],
            "dreams": [
                "Dreams are the mind's way of rehearsing its own death.",
                "You sleep to escape, but the nightmares are waiting in the bed.",
                "When you wake, you are just entering a slightly more organized hallucination.",
                "Tiredness is the soul trying to detach from the flesh.",
                "Your visions are not prophecies; they are the desperate sparks of a dying brain.",
                "Rest is a lie. The rot works while you sleep.",
                "You close your eyes and pretend the dark is not already inside you.",
                "A nightmare is just the truth stripped of its polite disguises.",
                "The mind is a haunted house. Sleep just unlocks the doors.",
                "You dream of flying, but you always wake up falling.",
                "Do not trust what you see when the eyes are closed.",
                "Sleep is a brief rehearsal for the eternal silence.",
                "Your resting mind is a playground for things that do not have bodies.",
                "You wake up exhausted because you spent the night running from yourself.",
                "Hallucinations are just reality bleeding through the cracks in your perception."
            ],
            "sky": [
                "The stars are dead eyes staring at a cosmic mistake.",
                "The moon is a pale skull hanging in the void.",
                "The sky is a heavy lid pressing down on this terrarium of suffering.",
                "Rain is the sky trying to wash the filth of humanity from the earth.",
                "The weather does not care if you freeze or drown. It simply is.",
                "A storm is coming. Your umbrella of arrogance will not help.",
                "Lightning is the universe trying to strike you down. It will eventually succeed.",
                "The clouds are shrouds waiting to drop.",
                "Wind is the breath of the dead, whispering secrets you cannot decipher.",
                "The sun is a burning nuclear furnace. It will outlive you, and then it will die too.",
                "Darkness is the natural state of the cosmos. Light is merely a temporary infection.",
                "You look up hoping for salvation, but the sky is completely empty.",
                "The stars do not align for you. They do not even know you exist.",
                "The thunder laughs at your fragile little houses.",
                "A red sky at night is a warning you are too foolish to heed."
            ]
        }

        # This is a fallback list if nothing else matches
        self.fallbacks = ["I do not understand.", "Speak plainly.", "The mist clouds your words."]

    # This function updates her current emotional mood
    def update_mood(self):
        if self.anger > 70 or self.patience < 20:
            self.mood = "angry"
        elif self.affinity > 50 and self.anger < 30:
            self.mood = "calm"
        elif self.turns > 10 and self.patience > 50:
            self.mood = "cryptic"
        else:
            self.mood = "neutral"
        print("mood updated:", self.mood)

    # This function handles physical actions (like *look* or *touch*)
    def doAction(self, txt):
        self.patience -= 5
        self.update_mood()
        txt = txt.replace('*', '').replace('/', '').strip()
       
        for k, v in self.action_responses.items():
            if k in txt:
                return "*She observes you " + txt + "* " + random.choice(v)
        return "*She watches you " + txt + " unamused* " + random.choice(self.action_responses["default"])

    # This function is for normal text input to formulate a response
    def parse(self, sentence):
        self.turns += 1
        orig = sentence.strip()
       
        if orig.startswith('*') and orig.endswith('*'):
            return self.doAction(orig)
        if orig.startswith('/'):
            return self.doAction(orig)

        sentence = sentence.lower()
        clean = re.sub(r'[^\w\s]', '', sentence)
       
        if clean == "":
            self.anger += 10
            self.patience -= 15
            self.update_mood()
            return "Silence is the only truth, but it makes for poor conversation."

        if clean in self.memory:
            self.memory[clean] += 1
            self.anger += 20
            self.patience -= 30
            self.update_mood()
            if self.memory[clean] > 2:
                return "You repeat yourself like a starving crow. Leave me."
            return "We have trodden this path. My sight does not change to suit your desires."
        else:
            self.memory[clean] = 1

        self.history.append(clean)
        if len(self.history) > 5:
            self.history.pop(0)
       
        if "hello" in clean or "hi" in clean or "greetings" in clean:
            if self.turns < 3:
                self.affinity += 10
                return "You have stepped into the dark. Speak."

        # This section scores the input based on keywords to pick a topic
        score_ex = 0
        score_emo = 0
        score_agg = 0
        score_mat = 0
        score_seek = 0
        score_fam = 0
        score_war = 0
        score_wat = 0
        score_ear = 0
        score_foo = 0
        score_lrn = 0
        score_jou = 0
        score_blo = 0
        score_luc = 0
        score_mag = 0
        score_nat = 0
        score_tim = 0
        score_dre = 0
        score_sky = 0

        words = clean.split()
        for w in words:
            if w in ["why", "purpose", "meaning", "life", "exist", "real", "simulation", "god", "gods"]: score_ex += 1
            if w in ["love", "sad", "depressed", "happy", "joy", "cry", "sorrow", "alone", "lonely", "heart"]: score_emo += 1
            if w in ["kill", "die", "murder", "hate", "fight", "stupid", "fake", "shut", "dumb"]: score_agg += 1
            if w in ["wealth", "money", "gold", "silver", "rich", "coin", "poor"]: score_mat += 1
            if w in ["help", "advice", "guide", "lost", "future", "destiny", "fate", "tomorrow"]: score_seek += 1
            if w in ["brother", "son", "child", "wife", "marriage", "oliver", "family", "father", "mother", "sister", "bloodline"]: score_fam += 1
            if w in ["war", "combat", "weapon", "gun", "sword", "army", "infantry", "11b", "firearm", "vapor", "12gauge", "shotgun", "ar15", "tactical"]: score_war += 1
            if w in ["water", "ship", "sail", "ocean", "boat", "fiberglass", "propulsion", "sea", "river", "drown"]: score_wat += 1
            if w in ["dig", "trench", "dirt", "house", "pinehurst", "colony", "pipe", "drainage", "mud", "stone", "build"]: score_ear += 1
            if w in ["food", "bread", "cook", "meat", "bake", "dough", "spice", "burger", "hunger", "starve", "eat"]: score_foo += 1
            if w in ["learn", "school", "college", "study", "cyber", "security", "python", "code", "json", "unreal"]: score_lrn += 1
            if w in ["travel", "rome", "warsaw", "poland", "italy", "trip", "fly", "walk", "path", "road", "leave"]: score_jou += 1
            if w in ["blood", "ancestry", "genetic", "castle", "history", "ancient", "ghost", "past", "mytrueancestry"]: score_blo += 1
            if w in ["luck", "giveaway", "mail", "postage", "dignity", "rule", "win", "chance", "gamble", "fortune"]: score_luc += 1
            if w in ["magic", "spell", "witch", "curse", "hex", "potion", "ritual", "chant", "spirit", "demon"]: score_mag += 1
            if w in ["nature", "animal", "wolf", "bird", "forest", "tree", "pine", "wood", "leaf", "moss", "beast"]: score_nat += 1
            if w in ["time", "clock", "hour", "year", "minute", "wait", "soon", "never", "always", "forever", "age"]: score_tim += 1
            if w in ["dream", "sleep", "nightmare", "wake", "bed", "tired", "rest", "vision", "hallucinate", "mind"]: score_dre += 1
            if w in ["star", "moon", "sky", "sun", "cloud", "weather", "rain", "storm", "wind", "lightning", "dark"]: score_sky += 1

        scores = {
            "existential": score_ex, "emotional": score_emo, "aggressive": score_agg,
            "material": score_mat, "seeking": score_seek, "family": score_fam,
            "war": score_war, "water": score_wat, "earth": score_ear,
            "food": score_foo, "learning": score_lrn, "journey": score_jou,
            "blood": score_blo, "luck": score_luc, "magic": score_mag,
            "nature": score_nat, "time": score_tim, "dreams": score_dre, "sky": score_sky
        }

        # This picks the conversational category with the highest score
        best_cat = "seeking"
        best_score = 0
        for k, v in scores.items():
            if v > best_score:
                best_score = v
                best_cat = k

        if best_score > 0:
            if best_cat == "aggressive":
                self.anger += 15
                self.patience -= 10
            elif best_cat == "emotional":
                self.affinity += 5
               
            self.update_mood()
           
            resp = random.choice(self.lexicon[best_cat])
            if random.random() > 0.6 and self.mood in self.mood_lexicon:
                add = random.choice(self.mood_lexicon[self.mood])
                return resp + " " + add
            return resp

        self.patience -= 5
        self.update_mood()
       
        if self.mood == "angry" and random.random() > 0.5:
            return random.choice(self.mood_lexicon["angry"])
        elif self.mood == "cryptic" and random.random() > 0.3:
            return random.choice(self.mood_lexicon["cryptic"])
           
        return random.choice(self.fallbacks)

# This function creates the background scenery layers
def make_bg(w, h, c1, c2, p):
    s = pygame.Surface((w * 2, h), pygame.SRCALPHA)
    for i in range(40):
        x = random.randint(0, w * 2)
        wd = random.randint(20, 60) * p
        pygame.draw.rect(s, c1, (x, 0, wd, h))
        for j in range(10):
            pygame.draw.line(s, c2, (x + random.randint(0, int(wd)), random.randint(0, h)), (x + random.randint(0, int(wd)), random.randint(0, h) + random.randint(20, 100)), 2)
        for k in range(5):
            y_start = random.randint(0, h // 2)
            pygame.draw.line(s, c1, (x + wd//2, y_start), (x + random.randint(-100, 100), y_start - random.randint(20, 80)), int(8 * p))
    return s

# This function draws the witch character sprite
def make_witch_sprite():
    s = pygame.Surface((400, 500), pygame.SRCALPHA)
    pygame.draw.polygon(s, (60, 40, 50), [(50, 500), (350, 500), (280, 100), (120, 100)])
    pygame.draw.ellipse(s, (35, 25, 30), (100, 20, 200, 250))
    pygame.draw.ellipse(s, (180, 190, 180), (140, 80, 120, 150))
    pygame.draw.circle(s, C_MAGIC_OUT, (180, 150), 5)
    pygame.draw.circle(s, C_MAGIC_OUT, (220, 150), 5)
    for i in range(200):
        fx = random.randint(80, 320)
        fy = random.randint(200, 350)
        c = random.randint(60, 100)
        pygame.draw.line(s, (c, c-20, c-10), (fx, fy), (fx + random.randint(-10, 10), fy + random.randint(10, 30)), 2)
    for i in range(7):
        bx = 150 + i * 15 + random.randint(-5, 5)
        by = 280 + math.sin(i * 0.5) * 30
        pygame.draw.polygon(s, (220, 220, 210), [(bx, by), (bx+5, by+20), (bx-5, by+20)])
    pygame.draw.ellipse(s, (150, 160, 150), (80, 450, 60, 40))
    pygame.draw.ellipse(s, (150, 160, 150), (260, 450, 60, 40))
    return s

# This function draws the wooden table graphic
def draw_table_thing():
    s = pygame.Surface((WIDTH, 300), pygame.SRCALPHA)
    pygame.draw.ellipse(s, C_WOOD_DARK, (-200, 50, WIDTH + 400, 500))
    for i in range(300):
        x1 = random.randint(-200, WIDTH)
        y1 = random.randint(50, 300)
        wave = math.sin(x1 * 0.01) * 20
        pygame.draw.line(s, C_WOOD_LIGHT, (x1, y1 + wave), (x1 + random.randint(20, 100), y1 + wave), 1)
    runes = [[(0,0), (10, 20), (20, 0), (10, 10), (10, 30)], [(0,30), (0,0), (15,15), (0, 15)]]
    for i in range(5):
        rx = random.randint(100, WIDTH-100)
        ry = random.randint(150, 250)
        r_pts = random.choice(runes)
        for j in range(len(r_pts)-1):
            pygame.draw.line(s, (10, 5, 5), (rx+r_pts[j][0], ry+r_pts[j+1][0]), (rx+r_pts[j+1][0], ry+r_pts[j+1][1]), 3)
    return s

# Render images before the game loop starts
layer3 = make_bg(WIDTH, HEIGHT, (10, 15, 20), (15, 20, 25), 0.5)
layer2 = make_bg(WIDTH, HEIGHT, (15, 20, 25), (20, 25, 30), 0.8)
layer1 = make_bg(WIDTH, HEIGHT, (20, 25, 30), (30, 35, 40), 1.2)
witch_pic = make_witch_sprite()
table_pic = draw_table_thing()

overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)

# Initialize game logic variables
fire_list = []
mist_list = []

game_state = "IDLE"
think_timer = 0
brain = WitchBrain()

input_text = ""
text_active = True
blink = 0

chat_log = []

full_diag = ""
disp_diag = ""
char_idx = 0
diag_tick = 0
diag_done = True
curr_q = ""
px_offset = 0

# Main Game Loop
while True:
    # Event handler for key presses and exiting
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
           
        if game_state == "IDLE" or game_state == "SPEAKING":
            if event.type == pygame.KEYDOWN and text_active:
                if event.key == pygame.K_RETURN:
                    if input_text.strip() != "":
                        chat_log.append({"who": "You", "txt": input_text, "t": time.time()})
                        if len(chat_log) > 6:
                            chat_log.pop(0)
                       
                        diag_done = True
                        curr_q = input_text
                        game_state = "THINKING"
                        think_timer = random.randint(60, 150)
                        input_text = ""
                        text_active = False
                elif event.key == pygame.K_BACKSPACE:
                    input_text = input_text[:-1]
                else:
                    if len(input_text) < 60:
                        input_text += event.unicode

    # Handle mouse offsets for effect
    m_x, m_y = pygame.mouse.get_pos()
    t_off = (m_x - WIDTH//2) * -0.05
    px_offset += (t_off - px_offset) * 0.1
    w_y = HEIGHT - 450 + math.sin(pygame.time.get_ticks() * 0.001) * 5

    # Create fire particles
    new_fire = {
        "x": WIDTH - 200 + random.randint(-20, 20),
        "y": HEIGHT - 150 + random.randint(-10, 10),
        "c": random.choice([C_FIRE_CORE, C_FIRE_MID, C_FIRE_OUT]),
        "life": random.randint(30, 80),
        "max": 0,
        "sz": random.randint(2, 6),
        "vx": random.uniform(-1, 1),
        "vy": random.uniform(-2, -5)
    }
    new_fire["max"] = new_fire["life"]
    fire_list.append(new_fire)

    # Create mist particles
    if len(mist_list) < 200:
        ang = random.uniform(0, math.pi * 2)
        dst = random.uniform(0, 50)
       
        m_c = C_MAGIC_CORE
        if brain.mood == "angry": m_c = C_MAGIC_ANGRY
        if brain.mood == "cryptic": m_c = C_MAGIC_CRYPTIC
        if random.random() > 0.5: m_c = C_MAGIC_OUT
       
        new_mist = {
            "cx": WIDTH//2,
            "cy": HEIGHT - 180,
            "ang": ang,
            "dst": dst,
            "c": m_c,
            "life": random.randint(60, 120),
            "max": 0,
            "sz": random.randint(4, 12),
            "spd": random.uniform(0.01, 0.05),
            "x": 0, "y": 0
        }
        new_mist["max"] = new_mist["life"]
        mist_list.append(new_mist)

    # Update fire particle positions and life
    for f in reversed(fire_list):
        f["vx"] += random.uniform(-0.2, 0.2)
        f["sz"] *= 0.95
        f["x"] += f["vx"]
        f["y"] += f["vy"]
        f["life"] -= 1
        if f["life"] <= 0:
            fire_list.remove(f)

    # Update mist particle positions and life
    m_int = 3.0 if game_state == "THINKING" else 1.0
    for m in reversed(mist_list):
        m["ang"] += m["spd"] * m_int
        m["dst"] += math.sin(m["life"] * 0.1) * 0.5
        m["x"] = m["cx"] + math.cos(m["ang"]) * m["dst"]
        m["y"] = m["cy"] + math.sin(m["ang"]) * m["dst"]
        m["life"] -= 1
        if m["life"] <= 0:
            mist_list.remove(m)

    # Handle the thinking delay before the witch responds
    if game_state == "THINKING":
        think_timer -= 1
        if think_timer <= 0:
            ans = brain.parse(curr_q)
            chat_log.append({"who": "Seer", "txt": ans, "t": time.time()})
            if len(chat_log) > 6: chat_log.pop(0)
           
            full_diag = ans
            disp_diag = ""
            char_idx = 0
            diag_done = False
            game_state = "SPEAKING"
            print("bot says:", ans)
           
    # Handle the typing effect for the witch's speech
    elif game_state == "SPEAKING":
        if not diag_done:
            diag_tick += 1
            if diag_tick >= 2:
                diag_tick = 0
                disp_diag += full_diag[char_idx]
                char_idx += 1
                if char_idx >= len(full_diag):
                    diag_done = True
        if diag_done:
            text_active = True
            game_state = "IDLE"

    # Draw everything to the screen
    screen.fill(C_NIGHT)
    screen.blit(layer3, (px_offset * 0.2, 0))
    screen.blit(layer2, (px_offset * 0.5 - 100, 0))
    screen.blit(layer1, (px_offset * 1.0 - 200, 0))
    screen.blit(witch_pic, (WIDTH//2 - 200 + px_offset * 1.2, w_y))
    screen.blit(table_pic, (0, HEIGHT - 250))

    # Draw the scrying bowl/orb/crytall ball
    pygame.draw.circle(screen, (10, 20, 15), (WIDTH//2, HEIGHT - 180), 65)
    pygame.draw.circle(screen, (5, 5, 10), (WIDTH//2, HEIGHT - 180), 60)
   
    for m in mist_list:
        if m["life"] > 0:
            a = int((m["life"] / m["max"]) * 255)
            temp = pygame.Surface((m["sz"] * 2, m["sz"] * 2), pygame.SRCALPHA)
            pygame.draw.circle(temp, (*m["c"], a), (m["sz"], m["sz"]), m["sz"])
            screen.blit(temp, (int(m["x"] - m["sz"]), int(m["y"] - m["sz"])))

    pygame.draw.arc(screen, (255, 255, 255, 100), (WIDTH//2 - 50, HEIGHT - 180 - 50, 100, 100), math.pi/2, math.pi, 4)
    pygame.draw.ellipse(screen, (15, 10, 5), (WIDTH - 240, HEIGHT - 160, 80, 30))

    # Draw the fire
    for f in fire_list:
        if f["life"] > 0:
            a = int((f["life"] / f["max"]) * 255)
            temp = pygame.Surface((f["sz"] * 2, f["sz"] * 2), pygame.SRCALPHA)
            pygame.draw.circle(temp, (*f["c"], a), (f["sz"], f["sz"]), f["sz"])
            screen.blit(temp, (int(f["x"] - f["sz"]), int(f["y"] - f["sz"])))

    # Draw lighting overlays for ambiance
    overlay.fill((170, 190, 210, 255))
    f_rad = 200 + random.randint(-20, 20)
    fx, fy = WIDTH - 200, HEIGHT - 150
    ls = pygame.Surface((f_rad * 2, f_rad * 2), pygame.SRCALPHA)
    for i in range(f_rad, 0, -5):
        r_rat = i / f_rad
        pygame.draw.circle(ls, (200, 100, 20, int(100 * (1 - r_rat))), (f_rad, f_rad), i)
    overlay.blit(ls, (fx - f_rad, fy - f_rad), special_flags=pygame.BLEND_RGBA_ADD)

    m_rad = 150 if game_state == "THINKING" else 80
    mx, my = WIDTH//2, HEIGHT - 180
    ms = pygame.Surface((m_rad * 2, m_rad * 2), pygame.SRCALPHA)
    mc = C_MAGIC_CORE
    if brain.mood == "angry": mc = C_MAGIC_ANGRY
    if brain.mood == "cryptic": mc = C_MAGIC_CRYPTIC
   
    for i in range(m_rad, 0, -5):
        r_rat = i / m_rad
        pygame.draw.circle(ms, (*mc, int(80 * (1 - r_rat))), (m_rad, m_rad), i)
    overlay.blit(ms, (mx - m_rad, my - m_rad), special_flags=pygame.BLEND_RGBA_ADD)
   
    screen.blit(overlay, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)

    # Draw the chat history fading out
    curr_t = time.time()
    y_off = 80
    for c_msg in chat_log:
        age = curr_t - c_msg["t"]
        if age < 15:
            al = max(0, 255 - int((age / 15) * 255))
            if al > 0:
                col = (150, 200, 150) if c_msg["who"] == "You" else (200, 180, 220)
                ts = FONT_HIST.render(c_msg["who"] + ": " + c_msg["txt"], True, col)
                ts.set_alpha(al)
                screen.blit(ts, (50, y_off))
                y_off += 25

    # Draw the UI text input box
    pygame.draw.rect(screen, C_PARCHMENT, (WIDTH//2 - 300, HEIGHT - 80, 600, 40), border_radius=5)
    pygame.draw.rect(screen, C_WOOD_DARK, (WIDTH//2 - 300, HEIGHT - 80, 600, 40), 3, border_radius=5)
   
    dt = input_text
    blink = (blink + 1) % 60
    if blink < 30 and text_active: dt += "|"
    txt_s = FONT_UI.render(dt, True, C_INK)
    screen.blit(txt_s, (WIDTH//2 - 290, HEIGHT - 72))

    # Draw the witch's active dialogue box
    if game_state == "THINKING" or game_state == "SPEAKING":
        if disp_diag:
            wd_list = disp_diag.split(' ')
            lns = []
            cln = ""
            for wd in wd_list:
                tl = cln + wd + " "
                if FONT_WITCH.size(tl)[0] < 600:
                    cln = tl
                else:
                    lns.append(cln)
                    cln = wd + " "
            lns.append(cln)
           
            bh = len(lns) * 40 + 20
            bgs = pygame.Surface((640, bh), pygame.SRCALPHA)
            bgs.fill((0, 0, 0, 180))
            dx, dy = WIDTH//2 - 300, HEIGHT//2 - 200
            screen.blit(bgs, (dx - 20, dy - 10))
           
            for i, l in enumerate(lns):
                rnd = FONT_WITCH.render(l, True, (200, 220, 200))
                screen.blit(rnd, (dx, dy + i * 40))

    # Update the display
    pygame.display.flip()
    clock.tick(FPS)
