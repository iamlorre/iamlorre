---
name: blender-ai-film
description: Direct AI video like a film crew instead of rolling the dice on prompts. Claude builds the set and the camera move in Blender, turns it into finished pictures of each location, and renders every scene with a video model so the camera, the place and the people stay the same from shot to shot. Use this whenever the user wants an AI short film, ad, product showcase, music video, game-style cutscene or any AI video with more than one shot, mentions Blender together with AI video, wants themselves or an AI character placed in a scene or in their own real footage, or complains that AI video ignores the prompt, changes the location, duplicates people or looks like slop.
---

# Blender AI Film

A way to make AI video that follows direction. It works for any story, genre or look: a skit, a short film, an ad, a music video, a product showcase, a game-style sequence. The story, characters, lines and look always come from the user.

## Why this exists

Text alone cannot pin down a camera or a place. Describe a shot in words and the model invents a different angle, a different room and sometimes a different person every time, so people re-roll and burn credits. The fix is to stop describing those things and hand them over instead:

| The model needs | Give it | Made in |
|---|---|---|
| The camera | A grey video of the empty set with the real camera move | Blender |
| The place | A finished picture of that set | Image model, from a Blender still |
| The people | A character sheet per person | Image model or the user's photos |
| The acting | Words | The prompt |

Text is only used for what text is good at: what people do and say.

## The four rules

Each of these was learned by getting it wrong first. They matter more than any prompt wording.

1. **Blender carries the set and the camera, never the acting.** Leave people out of the Blender video. A video model copies whatever moves in the reference: put a stand-in figure there and the result inherits its body shape and its stiff motion, even when the prompt says to ignore it. Rigid things that must hit a mark, such as a car, a door or a thrown object, can stay.
2. **One generation is one place and one continuous camera move.** Cuts are made in the edit. Every cut inside a generation forces the model to place everyone again from nothing, which is where duplicated people, teleporting and changing sets come from.
3. **Every location gets a finished picture, made from a Blender still of that same set.** This keeps the room identical across takes and angles, and it keeps recurring objects such as a car the same.
4. **Pictures are references, not first frames.** A still used as the first frame freezes the action into a posed image. The one exception is an end frame when a take has to arrive exactly on real footage.

## First: check the connections

Before any question or plan, test both connections with a real call. A tool being listed does not prove it answers.

- **Blender:** run one line of Python in Blender that returns its version. If there is no Blender tool, or the call fails, Blender is not connected or not open.
- **Higgsfield:** make one cheap call, such as the balance or the model catalog. If there is no Higgsfield tool, or the call fails, it is not connected.

Tell the user the result in one line, for example "Blender 5.x connected, Higgsfield connected". If either is missing, stop and say exactly which one, with the fix:

- **Blender:** add the Blender connector in Claude Desktop's connector settings, install the Blender MCP add-on inside Blender, and start the connection from inside Blender. Blender has to be open with the connection started in every session.
- **Higgsfield:** add a custom connector with the URL `https://mcp.higgsfield.ai/mcp`, press Connect and sign in to Higgsfield.

Do not ask creative questions or plan until both answer. Once they do:

- Look up the video model's current limits (durations, resolutions, modes, reference roles) with the model catalog tool; don't trust remembered numbers. This skill is written against Seedance 2.5, which takes a reference video plus reference images.
- A way to reach the user's project folder is strongly preferred, so Blender output lands where they can see it.

## Working rules

- **Plan first, then wait for go.** Nothing is generated or uploaded until the user says so. The idea is theirs: add timing, cameras and prompts, never rewrite their story or lines.
- **Stop at four checkpoints.** After the plan, after the Blender camera (show the check stills), after the pictures (the user picks), and after the first rendered take. Each time, show the thing and wait for a clear yes before going on.
- **Prove one take before making the rest.** Render a single take, look at it properly, show it, and only then do the others. A wrong assumption found on take one costs minutes; found on take eight it costs the evening.
- **Look before you claim.** Judge a result from full-size frames and a dense strip of frames, not from thumbnails, file sizes or motion numbers. You cannot hear audio: transcribe it, and say plainly that the sound still needs a human ear.
- **People are sensitive.** Take identity from the person's photos or sheet. Describe build and outfit in positive terms only, and never list facial features: the model exaggerates whatever you name. If the person says a result is unflattering, fix the brief, don't argue.
- **Stay within content rules.** Don't recreate existing characters, logos or brands; write original equivalents. Never name a franchise in a prompt.

## Phase 1: Plan the takes

### Start with a short back-and-forth

The idea is the user's. Your job here is to turn it into choices they can click, not to rewrite it. Read what they wrote, then ask only about what they have not already said. Use the question tool with clickable options when it is available (they can always type their own answer). Two rounds at most, up to four questions a round:

- **Format:** the length, and wide, vertical or square.
- **What appears:** a product only, a person, or both. For a product, its name and what is on the label. For a person, whether photos or a sheet exist.
- **The look:** offer three or four concrete looks that fit the idea, each in a few words, such as "dark studio, hard rim light, water drops" or "bright daylight, sports field, handheld".
- **The camera:** slow and premium, fast and punchy, or one continuous move.
- **Words and sound:** a tagline or a spoken line, with the exact wording.
- **Real footage:** whether any part is filmed by them.

After each round, say back in one line what is now decided. When the user answers "you choose", choose, say what you chose and carry on.

A real brand the user names is a reference for the feeling only. Invent a name and a design for the product; never copy a real brand's name, logo or label.

### Then plan the takes

Split the story by location. Each location becomes one take.

For every take write down:

- **Length**, in whole seconds, inside the model's limit. Six to twelve seconds is a good range.
- **The camera move as three to six beats**, the way a camera operator would say it: "follow them in from behind, swing round to his face, whip over to her on the counter, pull back wide".
- **What happens on each beat**, with seconds, and every spoken line.
- **Where each person is**, in screen terms (left, right, foreground), and which way vehicles travel. Decide these once and keep them for the whole film.
- **How it hands over to the next take**: cut on an action, a flash, someone leaving frame.

Camera habits that help:

- Keep people large in frame. A wide shot where a person is tiny reads as a toy.
- Low and close makes someone look tall and important.
- A whip pan is the natural way to move between two people in one take.
- Something that cannot be one move, such as sky to street, is two takes joined on an action.

**When the user names a look** ("like <a game or film>"): find official stills of it, look at them, and write one short look line covering render quality, light, palette and lens. Keep its logos, characters and signature items out, so the result evokes the look while staying original.

Show the plan and get a go before building.

## Phase 2: Build the set and the camera in Blender

Work in one scene, 24 fps, real-world metres.

- **Sets:** simple blocks at true scale are enough. Give vehicles seats and open sight lines so an interior camera can see out.
- **No people.** Keep their positions in your notes as coordinates so you can aim the camera at where a head or a chest will be.
- **Camera:** one camera with a Track To constraint on an empty. Key the camera position and the aim point at each beat. Use linear interpolation so nothing drifts between keys, and add a little shake.
- **Camera riding with a vehicle:** sample the vehicle's position every few frames and key the camera at an offset from it.
- **Timing:** it is fine to key a take at one length and stretch the exported video to a whole number of seconds afterwards.
- **Check every take before exporting:** render a few small stills along it and look at them together. Fix a camera inside geometry, a blocked view, or a frame that shows nothing.

Export two things:

1. **One grey video** containing all takes, with no labels or overlays. Workbench at 1280×720 is plenty.
2. **One layout still per location**: a frame that shows as much of that set as possible.

`scripts/blender_camera.py` has helpers for all of this: keying waypoints, following an object, shake, linear keys, check stills and the export. Paste it into a Blender Python call once and reuse the functions. If the file is not there, write the same few helpers yourself; the notes below cover what goes wrong.

Blender details that cost time when forgotten:

- Blender 5 stores animation in layered actions. Reach the curves through `action.layers → strips → channelbags → fcurves`.
- Set `image_settings.media_type` to `VIDEO` before choosing FFMPEG, and back to `IMAGE` for stills.
- Resize an existing object with `dimensions`, not by overwriting `scale`: many primitives already carry a scale.
- A keyed `hide_render` wins over a value you set by hand. Remove the keys first.
- Keep tool output small. Printing every keyframe of an object floods the conversation.

## Phase 3: Get the files to the video service

The machine running Blender often cannot reach the video service's upload host. What works:

- Put the grey video and the layout stills in one folder and ask the user to select them all in the upload widget. One round can carry many images and one video.
- Cut the video into takes inside the service's own sandbox with ffmpeg, stretch to whole seconds there, and upload the pieces from the sandbox. The sequence there is: request an upload URL, `curl -X PUT` the file to it with the matching `Content-Type` and `If-None-Match: *`, then confirm the upload.
- A finished generation can usually be used directly as an input by its job ID, with no upload.

## Phase 4: Make the location pictures

Run each layout still through an image model that keeps composition.

```
Turn this grey 3D blockout into the finished photoreal location. Keep the exact camera
position, perspective and layout: every wall, opening and large object stays where it is.
<What the place is, time of day, materials, light.>
<What each placeholder becomes: "the black open frame is a low black coupe with a closed roof".>
Completely empty of people.
<Look: for example "photorealistic, physically based materials, anamorphic lens, fine film grain".>
No readable text, no logos, no UI.
```

Start with the most important location and make two to four versions of it, with clearly different looks inside what the user chose. Show them together and let the user pick. The picked one sets the look: reuse its look line for every other location picture and for every take.

Look at every picture. The layout must match the blockout, it must be empty of people, and an object that appears in several locations must look the same in each.

## Phase 5: Characters

- **An invented character:** use the user's sheet, or make one from their description.
- **A real person:** build the sheet from their own photos. Ask for the lead-character version of them and let the photos carry the likeness. When cropping faces from footage, crop true squares and pick six to nine angles (front, three-quarter left and right, profiles); never squash a non-square crop into a square.
- **A product:** treat it like a character. Make one sheet of it on a plain background (front, back, three-quarter view) in two to four design options, and let the user pick. In Blender, a simple stand-in of the right size and shape can stay in the video, because a product is a rigid object that has to hit its mark.
- State build in the prompt in plain positive words, for example "tall, lean and athletic". Left unstated, build drifts between takes.

## Phase 6: Render the takes

Per take, send:

- **Reference video:** that take's grey video.
- **Reference images:** the character sheets for whoever appears, plus the location picture.
- **No start image.**

```
One continuous N-second take, no cuts. <One line: what kind of video and what happens.>

@video1 is a grey Blender camera previs of the empty set. Follow its camera path, framing,
lens and timing exactly and preserve the layout. It contains no people: every person and all
movement come from this text. Do not render grey, polygonal or simplified graphics.
<Say what any leftover placeholder is.>
@image1 defines <NAME>'s identity: face, hair, outfit and build. <Build and outfit in a line.>
@image2 defines <NAME>'s identity: ...
@image3 defines the location's finished appearance: <what it shows>.
Use the sheets for identity only, never their backgrounds.

0-2.5 s: <where the camera is> <who is where, screen-left or right> <what they do>.
2.5-5 s: <camera beat> <action>.
Dialogue language: <language>. <NAME> says, <tone>: {The line.}
...

Natural human motion with real weight and timing, grounded acting, nothing robotic.
Exactly one <NAME> and one <NAME>; neither ever appears twice.

Look: <the same look line in every take>.
Audio: <sounds>. No music. Only the lines above.
No readable text, logos, HUD, subtitles or watermark.
```

What makes the difference:

- Take the beat times from the Blender keys, so the words and the camera agree.
- Say where each person is on every beat. With no stand-in in the video, the text is the only blocking.
- "Exactly one of each, nobody appears twice" prevents most duplicates.
- If something must stay visible, such as a bare face, say so directly. An outfit detail like a scarf will otherwise turn into a mask in a robbery scene.
- Use one identical look line across all takes so the film holds together.
- Each generation invents its own voice for a character. Tell the user early that voices need unifying in the edit.

## Phase 7: Check every take

`scripts/qc_strip.sh` downloads a result and builds a strip of frames at four per second, with timestamps, and lists any cuts it finds. Without the script, do the same with ffmpeg: sample four frames per second, tile them with timestamps, and run scene detection.

Go through each take and confirm:

- There are **no cuts** inside it.
- **Count the people** across the strip: one of each, never two.
- The **set is the same** from first frame to last and matches the location picture.
- Faces match the sheets, and everyone is on the agreed side of frame.
- The **movement reads as a person**: weight shifts, steps, a believable way of getting up or turning.
- A **transcript** shows every line, in the right language, at about the right time.

When a take fails, re-render only that take with one targeted change, and check it the same way.

## Phase 8: Working with the user's real footage

- **Putting an AI character into real footage.** Use the model's video-edit mode on the clean clip, with the character's sheet as a reference. First transcribe the clip and detect silences to find the pauses for the character's lines. The prompt needs: exact placement, relative height, "both feet on the floor", where they look, each line with its time, and that the real person, the room and the camera stay unchanged. Afterwards put the real person's original audio back, keeping the generated sound only where the character speaks.
- **Trim before you edit.** Cutting the real clip down to the lines that matter first gives a tighter opening and a cheaper render.
- **Continuing past the end of a clip.** Video-extension mode carries the same shot forward. It suits a transition out of the real world.
- **Arriving back on real footage.** Give the last take the real frame as its end image.

## Phase 9: Hand over for the edit

Give the user:

- The takes in order with their lengths, and where each cut falls.
- What still needs doing by hand: one music and ambience bed across the cuts, unifying voices, upscaling if the renders were below final resolution.
- A note that every take's grey Blender video and its finished render share the same camera and length, so cutting between them makes an instant before-and-after.
