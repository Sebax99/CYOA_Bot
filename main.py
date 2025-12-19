from StoryTeller import StoryTeller
import time

import PreMadeStories


if __name__ ==  '__main__':
    story_teller = StoryTeller(PreMadeStories.TemplateStory())


    while(True):
        user_input: str = input()
        response: str = story_teller.user_input(user_input)

        # response_splitted = response.split('\n')

        # for i, parag in enumerate(response_splitted):
        #     if parag == '':
        #         print(f'\n\nPress Enter to contiue ({i}/{response_splitted.__len__()})...')
        #         input()
        #         continue
        #     # print('\n')


        for paragraph in response.split('\n\n'):
            row_max_length = 100
            curr_row_length = 0
            for word in paragraph.split(" "):
                curr_row_length += word.__len__()

                if "\n" in word:
                    curr_row_length = 0

                if curr_row_length >= row_max_length:
                    word = "\n" + word
                    curr_row_length = 0    
                    
                print(word + " ", end='', flush=True)
                time.sleep(0.025)

            input('...')
            print('\n')

