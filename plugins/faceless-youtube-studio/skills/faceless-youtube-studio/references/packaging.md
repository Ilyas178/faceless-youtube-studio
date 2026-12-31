# Stages 4 to 6: ideas, titles, thumbnail

All three need the 10 outlier titles from stage 2. If the plan has none, do that part of stage 2 first; without it, ideas are guesses.

## 4. Video ideas

Act as a producer who cares about clicks and watch time. Work out what made the outliers work, then create 30 original ideas. For each:

1. Working title under 60 characters
2. The question that makes people click
3. Why they would keep watching to the end
4. Click potential out of 10

Make ideas bold, specific and clear within 1 second. Remove any that score under 7 or that real sources could not support, and do not pad the list back to 30. Name the first 5 to make, in order, with a reason.

## 5. Titles

Write 20 titles for the chosen idea:

1. Under 60 characters, so mobile does not cut them off
2. Simple words a 5th grader can read
3. 1 clear curiosity gap in each
4. A number, a name or a strong detail where it fits
5. Nothing the video will not fully deliver

Check lengths instead of estimating. With a shell, save the titles one per line and run:

```
python3 ${CLAUDE_SKILL_DIR}/scripts/check_text.py titles titles.txt
```

Score each out of 10 for curiosity and clarity. Show only the top 3, why each works, and which 2 to A/B test first.

## 6. Thumbnail

Act as a thumbnail designer. Develop 3 clearly different concepts, each with:

1. The 1 main subject and where it sits in the frame
2. The emotion or question it creates within 1 second
3. The background and 2 main colours, matching the channel
4. Text of 3 words or fewer that does not repeat the title

Use at most 3 elements, and keep the bottom right corner empty for the timestamp.

Write a detailed 16:9 image prompt for each. Say which is most likely to win the click and why; this is a judgement, so suggest testing it. If an image tool is available, make the image, look at it at phone size, and fix misspelled text, odd hands or faces, and clutter before showing it.
