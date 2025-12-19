class StoryInitiator:
        def __init__(self, genre: list):
            self.respond_rules = (
                "Do not finish the story, only help the author get started. Only answer with the start of the story."
            )

            # TODO: MAKE THIS BETTER!
            if type(genre) == str:
                self.genre = genre
            if type(genre) == list:
                self.genre = ''
                if genre.__len__() == 1:
                    self.genre = genre[0]
                else:
                    for i, g in enumerate(genre):
                        if i == genre.__len__() - 1:
                            self.genre += f'and {g}'
                        else:
                            self.genre += f'{g}, '

            self.system_context: str = (
                f"You are a renowend autoher who is notably famous within the {self.genre} genre. "
                f"You have been tasked to help another author out by providing a start to a short story in the {self.genre} genre. "
                "The story will be based on the a descriptive input from the user. "
                "Use a lot of dialog to make the story intresting. "
                f"{self.respond_rules} "
            )


class StoryAdvancer():
    def __init__(self, backstory: str):

        self.backstory = backstory

        self.example_old: str = (
            "**The story thus far**: \n"
            "Tina fluttered down from the lilac grove, wings shimmering like drops of morning dew. "
            "She had been out gathering moonlight petals, a rare delicacy for the elders, when she noticed something strange—no lights twinkled in the valley below. "
            "Her heart quickened. "
            "By now, the town should have been glowing with lanterns and laughter. "
            "\n\n"
            "She darted faster, the cool air rushing past her ears, until she landed where her home should have been. "
            "But the meadow was bare—no cottages woven from reeds, no cobblestone paths, no voices calling out in song. "
            "Only silence, and the faint scent of smoke. "
            "\n\n"
            "Tina stepped forward, her tiny hands trembling. "
            "She whispered the names of her friends, her family, anyone—but the wind swallowed her words whole. "
            "Then she saw it: a trail of shimmering dust, faint but unmistakable, leading into the dark forest. " 
            "\n \n"
            "**Next:** Tina follows the trail alone."
            "\n \n"
            # "*Response* \n"
            "Tina pressed her palm against her chest, steadying the frantic rhythm of her heartbeat. "
            "“If no one else is here,” she whispered, “then I’ll have to be brave enough for all of us.” "
            "The trail of shimmering dust pulsed faintly, as though alive, and she stepped onto it with cautious wings."
            "\n\n"
            "The forest loomed ahead, tall pines crowding close, their shadows stretching like fingers. "
            "Each time she moved forward, the glow of the trail brightened, pulling her deeper beneath the canopy. "
            "Strange whispers brushed her ears—snatches of laughter, sighs of sorrow—yet when she turned, nothing stirred but the leaves."
            "\n\n"
            "Hours might have passed—or minutes. "
            "Time felt uncertain here. "
            "At last, she came upon a clearing where the dust gathered in a great spiral on the ground, glowing brighter than moonlight. "
            "Tina knelt to touch it, and the instant her fingers brushed the spiral, the earth trembled beneath her feet."
            "\n\n"
        )
        
        self.example:str = (
            "**The story thus far**: \n"
            "Tina fluttered down from the lilac grove, wings shimmering like drops of morning dew. "
            "She had been out gathering moonlight petals, a rare delicacy for the elders, when she noticed something strange—no lights twinkled in the valley below. "
            "Her heart quickened. "
            "By now, the town should have been glowing with lanterns and laughter. "
            "\n\n"
            "She darted faster, the cool air rushing past her ears, until she landed where her home should have been. "
            "But the meadow was bare—no cottages woven from reeds, no cobblestone paths, no voices calling out in song. "
            "Only silence, and the faint scent of smoke. "
            "\n\n"
            "Tina stepped forward, her tiny hands trembling. "
            "“H-Hello? Is anyone there?” "
            "Her voice cracked in the empty field. "
            "No one answered. "
            "Then she saw it: a trail of shimmering dust, faint but unmistakable, leading into the dark forest."
            "\n\n"
            "**Next:** Tina follows the trail alone."
            "\n\n"
            "Tina pressed her palm against her chest, steadying the frantic rhythm of her heartbeat. "
            "“If no one else is here,” she whispered, “then I’ll have to be brave enough for all of us.” "
            "\n\n"
            "The forest loomed ahead, tall pines crowding close, their shadows stretching like fingers. "
            "The dust pulsed faintly, as though alive. "
            "“You want me to follow you… don’t you?” she said to it, almost expecting an answer. "
            "The glow brightened, pulling her deeper beneath the canopy."
            "\n\n"
            "Whispers brushed her ears—snatches of laughter, sighs of sorrow. "
            "“Who’s there?!” Tina called out, wings twitching nervously. "
            "Only the rustle of leaves replied. "
            "“Stop it… you’re just scaring yourself,” she muttered, shaking her head."
            "\n\n"
            "At last, she came upon a clearing where the dust gathered in a great spiral on the ground, glowing brighter than moonlight. "
            "She crouched down, biting her lip. "
            "“What… what are you?” she whispered. "
            "The moment her fingers brushed the spiral, the earth rumbled beneath her feet."
            "\n\n"
        )


        self.respond_rules = (
            "Respond with only the continuation of the story"
        )

        self.system_context: str = (
            "You are a storyteller, mainly focused on visual novels, which are very good at continuing a existing story.  "
            "You are tasked with continuing a story based on an action. "
            "Incorporate the action into the story seamlessly. "
            "Make sure to use a lot of dialog to make the stroy intersting. "
            "It is encourage to take a lot of liberty in how the sory should continue. Take different paths so the story does not become stale. "
            f"{self.respond_rules} "
            f"Example: \n{self.example}\n"
            f"Here is the story thus far:\n {self.backstory}"
        )


class StoryPathProvider():
    def __init__(self, story_description):
        self.respond_rules = (
            "Respond with only three paths in a json format. Like this: {\"paths\": [\"path1\", \"path2\", \"path3\"]}. "
            "Each path should have a maximum of three sentences, but idealy only one. "
        )
        self.system_context: str = (
                "You have been tasked with coming up with alternatives to how a story should continue. "
                f"Here is a short descrtiption of the story:\n {story_description}\n "
                "The continuations should make sense to what should happen next based on the story thus far. "
                "The options should be concrete actions on what do to and do not need a explanation to them. "
                "Please keep the actions simple and clear. "
                f"{self.respond_rules}"
            )

class StorySummerizer():
    def __init__(self):
        self.system_context: str = (
            "You have been tasked of summerizing a short story into a few keypoints. "
            "Make sure that the keypoints capture the important points of the story. "
            "A example is events that have affect the characters in the story. "
            "The keypoints purpose is to remind the reader of what has happend withoput going back in the story. "
            "Give the keypoints in a json like this: {\"keypoints\": [\"example1\", \"example1\", \"example13\"]}"
        )