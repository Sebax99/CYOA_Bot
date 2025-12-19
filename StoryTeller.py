from LLMClient import LLMClient, ResponseOptions

import PreMadeStories
import StoryAgents

from enum import Enum

import json
import re

class StoryState(Enum):
    NotStarted = 0
    AdvanceStory = 1
    ChoosePath = 2

class StoryTeller():

    def __init__(self, current_story: PreMadeStories.CurrentStory):

        self.current_story = current_story

        self.state = StoryState.NotStarted

        self.llm_client: LLMClient = LLMClient('llm_config.json')

        self.story_advancer = StoryAgents.StoryAdvancer(backstory=current_story.description)
        self.path_provider = StoryAgents.StoryPathProvider(story_description=current_story.description)
        self.story_initiator = StoryAgents.StoryInitiator(genre=current_story.genre)

        self.story: str = ""

        self.possible_paths: list = [] 

        self.story_keypoints: list = []

    
    def user_input(self, text: str) -> str:
        match self.state:
            case StoryState.NotStarted:
                prompt = self.current_story.description

                llm_output = self.llm_client.generate_response(
                    prompt, 
                    ResponseOptions(
                    context=self.story_initiator.system_context,
                    think=False
                    )
                )

                self.story += llm_output

                output = llm_output

                self.state = StoryState.ChoosePath

            case StoryState.AdvanceStory:
                options_index = int(text)
                choosen_path = self.possible_paths[options_index-1] if options_index != self.possible_paths.__len__() else input("Enter what will happen next: \n")
                
                self.story_advancer.backstory = self.story

                prompt = f"**Story thus far:** \n {self.story} \n**Next:** {choosen_path}"

                llm_output = self.llm_client.generate_response(
                        prompt, 
                        ResponseOptions(
                        context=self.story_advancer.system_context,
                        think=False
                        )
                    )
                
                self.story += f"\n{llm_output}"

                output = llm_output

                self.state = StoryState.ChoosePath
            
            case StoryState.ChoosePath:
                prompt = self.story

                llm_output = self.llm_client.generate_response(
                    prompt, 
                    ResponseOptions(
                    context=self.path_provider.system_context,
                    think=False
                    )
                )
                
                try:
                    json_str = re.search(r'\{[^{}]*path[^{}]*\}', llm_output) 
                    self.possible_paths = json.loads(json_str)["paths"]
                except:
                    print(llm_output)
                    print('\n')
                    print(json_str)
                    exit()

                self.possible_paths.append("Enter own...")

                output = ""
                print("What happens next?\n")
                for i, path_option in enumerate(self.possible_paths):
                    output += f"{i+1}) {path_option}\n\n"
                
                self.state = StoryState.AdvanceStory

        return output

