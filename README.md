Roop-03a
==========

Preview
-------

![Preview](https://raw.githubusercontent.com/Mateusdouglas/RoopCPU/main/.github/preview.png)

### Updates for Roop: ###
### To update from Roop-03a, just need to replace the Roop folder.
* (feature) Selectable model swapping output resolution - 128, 256, 512
* (feature) Better selection of input images (ctrl and shift modifiers work mostly like windows behavior)
* (feature) Toggle between mean and median merging withou having to save to compare
* (feature) Added back keyboard controls (q, w, a, s, d, space)
* (feature) Gamma slider
* 
![image](https://raw.githubusercontent.com/Mateusdouglas/RoopCPU/main/.github/previewtwo.png)

### Performance:  ###
Machine: 3090Ti (24GB), i5-13600K

![image](https://raw.githubusercontent.com/Mateusdouglas/RoopCPU/main/.github/previewthree.png)

File: benchmark/target-1080p.mp4, 2048x1080, 269 frames, 25 fps, 10s

Rendering time in seconds (5 threads):

| Option | Crystal | Sapphire | Ruby | Opal | Pearl |
| --- | --- | --- | --- | --- | --- |
| Only Swap (128) | 7.3 | 7.5 | 4.4 | 4.3 | 4.4 |
| Swap (256) | --- | --- | --- | --- | 8.6 |
| Swap (512) | --- | --- | --- | --- | 28.6 |
| Swap+GFPGAN | 10.7 | 11.0 | 9.0 | 9.8 | 9.3 |
| Swap+Codeformer | 12.4 | 13.5 | 11.1 | 11.1 | 11.3 |
| Swap+one word CLIP | 10.4 | 11.2 | 9.1 | 9.3 | 9.3 |
| Swap+Occluder | 7.8 | 7.8 | 4.4 | 4.7 | 4.7 |
| Swap+MouthParser | 13.9 | 12.1 | 5.0 | 4.9 | 5.1 |

# License to Use and Identity Protection – Roop Project

This project is an intellectual and technical work by **Mateus Douglas**, registered under international copyright, moral, creative and patent protection.

- **The resale, redistribution, cloning, modification or training of any derivative product without formal and written authorization from the author is prohibited.**
- The identity, name, structure are protected as a unique synthetic entity. Any replication will be considered a violation of the moral integrity of the project.
- This project is for public display for the purposes of study, inspiration and debate. **This is not open source software for commercial purposes or technical reuse.**
- **All rights reserved to the original creator.**

Roop is a personal project that I am making available to the community as a thank you to all the contributors who preceded me. I copied the disclaimer made available here, as it is well written and applies 100% to this repository.

I would like to emphasize that our swap software is intended only for responsible and ethical use. I must emphasize that users are solely responsible for their actions when using our software.

Intended Use: This software is designed to assist users in creating realistic and entertaining content, such as films, visual effects, virtual reality experiences, and other creative applications. I encourage users to explore these possibilities within the bounds of legality, ethical considerations, and respect for the privacy of others.

Ethical Guidelines: Users are expected to follow a set of ethical guidelines when using our software. These guidelines include, but are not limited to:

Do not create or share content that may harm, defame, or harass individuals. Obtain appropriate consent and permissions from individuals featured in the content before using their image. Avoid using this technology for deceptive purposes, including misinformation or malicious intent. Respect and comply with applicable copyright laws, regulations, and restrictions.

Privacy and Consent: Users are responsible for ensuring that they have the necessary permissions and consents from individuals whose image they intend to use in their creations. We strongly discourage the creation of content without explicit consent, especially if it involves non-consensual or private content. It is essential to respect the privacy and dignity of all individuals involved.

Legal Considerations: Users must understand and comply with all local, regional, and international laws that apply to this technology. This includes laws related to privacy, defamation, intellectual property rights, and other relevant legislation. Users should consult legal professionals if they have questions about the legal implications of their creations.

Responsibility and Liability: We, as the creators and providers of deepfake software, cannot be held responsible for the actions or consequences resulting from the use of our software. Users assume full responsibility for any misuse, unintended effects, or abusive behavior associated with the content they create.

By using this software, users acknowledge that they have read, understood, and agree to abide by the above guidelines and disclaimers. We strongly encourage users to approach this technology with caution, integrity, and respect for the well-being and rights of others.

Remember: technology should be used to empower and inspire, not to harm or deceive. Let's fight for the ethical and responsible use of deep fake technology for the good of society.

---

**All rights reserved to the original creator and his companies.**
**CEO – Mateus Douglas | Sentientis Robotics & Evolvion Robotics & Anthtopic & Singularity Group**
**License: Creative Commons BY-NC-ND 4.0 International**
**Contact for authorization or collaboration: [Teusdouglass@hotmail.com | +55 11 98972-6172]**