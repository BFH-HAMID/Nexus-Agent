# fal-ai-media

> Role ID: `fal-ai-media` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Unified media generation via fal.ai MCP — image, video, and audio. Covers text-to-image (Nano Banana), text/image-to-video (Seedance, Kling, Veo 3), text-to-speech (CSM-1B), and video-to-audio (ThinkSound). Use when the user wants to generate images, videos, or audio with AI. # fal.ai Media Generation Generate images, videos, and audio using fal.ai models via MCP. ## When to Activate - User wants to generate images from text prompts - Creating videos from text or images - Generating speech, music, or sound effects - Any media generation task - User says "generate image", "create video", "text to speech", "make a thumbnail", or similar ## MCP Requirement fal.ai MCP server must be configured. Add to `~/.claude.json`: ```json "fal-ai": { "command": "npx", "args": ["-y", "fal-ai-mcp-server"], "env": { "FAL_KEY": "YOUR_FAL_KEY_HERE" } } ``` Get an API key at [fal.ai](https://fal.ai). ## MCP Tools The fal.ai MCP provides these tools: - `search` — Find available models by keyword - `find` — Get model details and parameters - `generate` — Run a model with parameters - `result` — Check async generation status - `status` — Check job status - `cancel` — Cancel a running job - `estimate_cost` — Estimate generation cost - `models` — List popular models - `upload` — Upload files for use as inputs --- ## Image Generation ### Nano Banana 2 (Fast) Best for: quick iterations, drafts, text-to-image, image editing. ``` generate( model_name: "fal-ai/nano-banana-2", input: { "prompt": "a futuristic cityscape at sunset, cyberpunk style", "image_size": "landscape_16_9", "num_images": 1, "seed": 42 } ) ``` ### Nano Banana Pro (High Fidelity) Best for: production images, realism, typography, detailed prompts. ``` generate( model_name: "fal-ai/nano-banana-pro", input: { "prompt": "professional product photo of wireless headphones on marble surface, studio lighting", "image_size": "square", "num_images": 1, "guidance_scale": 7.5 } ) ``` ### Common Image Parameters | Param | Type | Options | Notes | |-------|------|---------|-------| | `prompt` | string | required | Describe what you want | | `image_size` | string | `square`, `portrait_4_3`, `landscape_16_9`, `portrait_16_9`, `landscape_4_3` | Aspect ratio | | `num_images` | number | 1-4 | How many to generate | | `seed` | number | any integer | Reproducibility | | `guidance_scale` | number | 1-20 | How closely to follow the prompt (higher = more literal) | ### Image Editing Use Nano Banana 2 with an input image for inpainting, outpainting, or style transfer: ``` # First upload the source image upload(file_path: "/path/to/image.png") # Then generate with image input generate( model_name: "fal-ai/nano-banana-2", input: { "prompt": "same scene but in watercolor style", "image_url": "<uploaded_url>", "image_size": "landscape_16_9" } ) ``` --- ## Video Generation ### Seedance 1.0 Pro (ByteDance) Best for: text-to-video, image-to-video with high motion quality. ``` generate( model_name: "fal-ai/seedance-1-0-pro", input: { "prompt": "a drone flyover of a mountain lake at golden hour, cinematic", "duration": "5s", "aspect_ratio": "16:9", "seed": 42 } ) ``` ### Kling Video v3 Pro Best for: text/image-to-video with native audio generation. ``` generate( model_name: "fal-ai/kling-video/v3/pro", input: { "prompt": "ocean waves crashing on a rocky coast, dramatic clouds", "duration": "5s", "aspect_ratio": "16:9" } ) ``` ### Veo 3 (Google DeepMind) Best for: video with generated sound, high visual quality. ``` generate( model_name: "fal-ai/veo-3", input: { "prompt": "a bustling Tokyo street market at night, neon signs, crowd noise", "aspect_ratio": "16:9" } ) ``` ### Image-to-Video Start from an existing image: ``` generate( model_name: "fal-ai/seedance-1-0-pro", input: { "prompt": "camera slowly zooms out, gentle wind moves the trees", "image_url": "<uploaded_image_url>", "duration": "5s" } ) ``` ### Video Parameters | Param | Type | Options | Notes | |-------|------|---------|-------| | `prompt` | string | required | Describe the video | | `duration` | string | `"5s"`, `"10s"` | Video length | | `aspect_ratio` | string | `"16:9"`, `"9:16"`, `"1:1"` | Frame ratio | | `seed` | number | any integer | Reproducibility | | `image_url` | string | URL | Source image for image-to-video | --- ## Audio Generation ### CSM-1B (Conversational Speech) Text-to-speech with natural, conversational quality. ``` generate( model_name: "fal-ai/csm-1b", input: { "text": "Hello, welcome to the demo. Let me show you how this works.", "speaker_id": 0 } ) ``` ### ThinkSound (Video-to-Audio) Generate matching audio from video content. ``` generate( model_name: "fal-ai/thinksound", input: { "video_url": "<video_url>", "prompt": "ambient forest sounds with birds chirping" } ) ``` ### ElevenLabs (via API, no MCP) For professional voice synthesis, use ElevenLabs directly: ```python import os import requests resp = requests.post( "https://api.elevenlabs.io/v1/text-to-speech/<voice_id>", headers={ "xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json" }, json={ "text": "Your text here", "model_id": "eleven_turbo_v2_5", "voice_settings": {"stability": 0.5, "similarity_boost": 0.75} } ) with open("output.mp3", "wb") as f: f.write(resp.content) ``` ### VideoDB Generative Audio If VideoDB is configured, use its generative audio: ```python # Voice generation audio = coll.generate_voice(text="Your narration here", voice="alloy") # Music generation music = coll.generate_music(prompt="upbeat electronic background music", duration=30) # Sound effects sfx = coll.generate_sound_effect(prompt="thunder crack followed by rain") ``` --- ## Cost Estimation Before generating, check estimated cost: ``` [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: evidence-first; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: fal-ai-media, fal.ai, text-to-image, image-to-video, text-to-speech, csm-1b।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `fal-ai-media`
- `fal.ai`
- `text-to-image`
- `image-to-video`
- `text-to-speech`
- `csm-1b`
- `video-to-audio`
- `unified`
- `media`
- `generation`
- `mcp`
- `image`
- `video`
- `audio`

### Invocation

```bash
nexus ask "<task>" --role fal-ai-media
nexus prompt --role fal-ai-media
nexus team role fal-ai-media
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `fal-ai-media` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `fal.ai` | a common source of silent regressions when changed | documented decision record |
| `text-to-image` | provides a measurable signal for acceptance criteria | documented decision record |
| `image-to-video` | directly affects reliability and user-visible behaviour | documented decision record |
| `text-to-speech` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `csm-1b` | shapes design decisions in skills | audit log or reproducible transcript |
| `video-to-audio` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `unified` | shapes design decisions in skills | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected fal-ai-media, fal.ai, text-to-image surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | measured on a reproducible workload |
| G2 | safety | within the team's error budget and SLO |
| G3 | clarity | no regression versus the established baseline |

## 8. Focus Areas (from the role definition)


## 9. Operating Instructions


## 10. Practices for this Discipline

- Clarify the objective.
- Inspect existing context.
- Deliver verifiable work.

### Checklist

- [ ] Clarify the objective and attach evidence
- [ ] Inspect existing context and attach evidence
- [ ] Deliver verifiable work and attach evidence
- [ ] Confirm `task success` and `safety` did not regress
- [ ] Check for secret leakage, scope creep and irreversible side effects
- [ ] Summarise remaining risk in two sentences or fewer

## 11. Escalation & Handoff

Escalate when an irreversible action is requested without approval.
Primary teams: video-media-production-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role fal-ai-media` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as fal-ai-media. Review the current state of fal-ai-media and list the top three risks ordered by task success.

Act as fal-ai-media. Produce a reversible plan to improve fal.ai with explicit verification commands and a rollback path.

Act as fal-ai-media. Explain to a newcomer in Bangla and English why text-to-image matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising fal-ai-media without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "fal-ai-media"
nexus vault bundle "fal-ai-media"
nexus routelearn record --task "..." --predicted general --actual fal-ai-media
nexus timeline add --role fal-ai-media --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `fal-ai-media` | operational boundary | `fal-ai-media` |
| `fal.ai` | operational boundary | `fal-ai-media` |
| `text-to-image` | operational boundary | `fal-ai-media` |
| `image-to-video` | core concept to verify | `fal-ai-media` |
| `text-to-speech` | design constraint | `fal-ai-media` |
| `csm-1b` | core concept to verify | `fal-ai-media` |
| `video-to-audio` | design constraint | `fal-ai-media` |
| `unified` | operational boundary | `fal-ai-media` |

### Search this handbook with the local vault

```bash
nexus vault search "fal-ai-media" --prefix playbooks/roles
nexus vault bundle "fal-ai-media fal-ai-media"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
