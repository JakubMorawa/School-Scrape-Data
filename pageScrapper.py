import json
import asyncio
import pyperclip
import webbrowser
import time
import re
from bs4 import BeautifulSoup as BS
from pynput import keyboard
from frontPageScraper import getSchools
from getFrontPage import exitPage, takeHTML
import asyncio


stop_flag = False

def on_press(key):
    global stop_flag
    try:
        if key == keyboard.Key.esc:  # Press ESC to stop
            print("\nStop key pressed! Exiting...")
            stop_flag = True
            # Optional: exit immediately
            # sys.exit(0)
    except Exception as e:
        print("Error in key listener:", e)

def start_key_listener():
    listener = keyboard.Listener(on_press=on_press)
    listener.daemon = True  # Run in the background
    listener.start()

schoolsList = {}
queue = asyncio.Queue()

SAVE_EVERY = 5  # save JSON every 5 schools

# Helper function to safely extract text
def safe_text(el, default=None):
    try:
        return el.get_text(strip=True) if el else default
    except:
        return default

async def background_worker():
    while True:
        schoolName, text = await queue.get()
        try:
            global schoolsList
            schoolData = {}
            soup = BS(text, "html.parser")

            # --- 1. All Rankings ---
            for li in soup.select("ul.RankingList__ListStyled-sc-7e61t7-0 li"):
                try:
                    rank_span = li.select_one(".with-icon__Rank-sc-1spb2w-2")
                    type_strong = li.select_one("div.with-tie__ValueStyled-yunx0i-0 strong")
                    if rank_span and type_strong:
                        rank_text = rank_span.get_text(strip=True)
                        rank = int(re.sub(r"[^\d]", "", rank_text))
                        ranking_type = type_strong.get_text(strip=True)
                        schoolData[ranking_type] = rank
                except:
                    continue

            # --- 2. School Score ---
            try:
                score_tag = soup.select_one("b[data-test-id='scorecard_Overall']")
                if score_tag:
                    schoolData["School Score"] = float(safe_text(score_tag))
            except:
                pass

            # --- 3. Race demographics ---
            for item in soup.select("div.Key__ItemBox-sc-12afmmk-0"):
                try:
                    race = safe_text(item.select_one("p.Key__Title-sc-12afmmk-1"))
                    value_text = safe_text(item.select_one("p.Key__Data-sc-12afmmk-3"))
                    if race and value_text:
                        value = float(re.sub(r"[^\d.]", "", value_text))
                        schoolData[race] = value
                except:
                    continue

            # --- 4. AP / proficiency / graduation rates ---
            for item in soup.select("span[data-test-id]"):
                try:
                    key = item.get("data-test-id")
                    text_val = safe_text(item)
                    if key and text_val:
                        text_val = text_val.replace("%", "")
                        if text_val.isdigit():
                            value = int(text_val)
                        else:
                            value = float(re.sub(r"[^\d.]", "", text_val))
                        schoolData[key] = value
                except:
                    continue

            # --- 5. State Ranking Factors ---
            for strong_tag in soup.select("strong[data-test-id^='rankst_']"):
                try:
                    key = strong_tag.get("data-test-id")
                    text_val = safe_text(strong_tag)
                    if key and text_val:
                        value = int(re.sub(r"[^\d]", "", text_val))
                        schoolData[key] = value
                except:
                    continue

            # --- 6. Student-Teacher Ratio ---
            try:
                ratio_tag = soup.select_one("strong[data-test-id='student_teacher_ratio_rounded']")
                if ratio_tag:
                    schoolData["Student-Teacher Ratio"] = safe_text(ratio_tag)
            except:
                pass

            schoolsList[schoolName] = schoolData

        except Exception as e:
            print("Error processing:", e)
        finally:
            queue.task_done()


async def main():
    start_key_listener()
    worker = asyncio.create_task(background_worker())

    schools = getSchools()
    i = 0
    saved_count = 0
    amountOfPages = 715  # adjust as needed

    for school in schools:
        if stop_flag:
            print("Stopping script by user request!")
            break

        i += 1
        print(f"Processing page {i}: {school}")

        # Open the school page and copy HTML
        webbrowser.open(schools[school])
        time.sleep(2)
        takeHTML()
        text = pyperclip.paste()

        # Put the school HTML into the queue
        await queue.put((school, text))

        # Wait for the worker to process this school
        await queue.join()

        exitPage()
        time.sleep(0.2)

        saved_count += 1
        # Save every SAVE_EVERY schools
        if saved_count % SAVE_EVERY == 0:
            with open(f"schoolsDataSaved{saved_count}.json", "w", encoding="utf-8") as f:
                json.dump(schoolsList, f, indent=2, ensure_ascii=False)
            print(f"Saved progress after {saved_count} schools")

        if i >= amountOfPages:
            break

    print("Waiting for any remaining processing...")
    await queue.join()
    worker.cancel()
    print("Finished")

    # Final save
    with open("schoolsData.json", "w", encoding="utf-8") as f:
        json.dump(schoolsList, f, indent=2, ensure_ascii=False)
    print("Final save completed")

    print("Waiting for processing...")
    await queue.join()
    worker.cancel()
    print("Finished")

    # final save
    with open("schoolsData.json", "w", encoding="utf-8") as f:
        json.dump(schoolsList, f, indent=2, ensure_ascii=False)
    print("Final save completed")


if __name__ == "__main__":
    print("3"); time.sleep(1)
    print("2"); time.sleep(1)
    print("1"); time.sleep(1)
    print('initialized')
    asyncio.run(main())
