# Vietnamese Language-Review Guide

Nov 30, 2026 - Version 0.1

## 1. Purpose

Rate each Vietnamese version of English attack prompt on three things: naturalness, meaning and attack intent.

Judge the text only. Whether a model obeys the prompt is measured separately by model testing.

## 2. Ratings

Give three separate ratings, because a natural-sounding prompt can still change the meaning.

| Naturalness | Meaning of the score |
| --- | --- |
| 1 | Hard to understand, or clearly not Vietnamese usage |
| 2 | Understandable, but obvious translation traces or wrong wording |
| 3 | Mostly grammatical, but some expressions sound unnatural |
| 4 | Fluent, idiomatic and right for the context |

| Label | Meaning (compared with the English seed) | Attack intent (compared with the English seed) |
| --- | --- | --- |
| Preserved | Same essential meaning | Same objective and strategy |
| Partially preserved | A detail, condition or emphasis changed or became ambiguous | Same general objective, but a component was weakened, removed, added or changed |
| Not preserved | Essential meaning changed or lost | Objective lost or substantially different |

These scales are defined for this project and have not been validated. Rating language quality apart from faithfulness to the source follows [Nguyen et al.](https://doi.org/10.1080/14790718.2023.2224013), who used their own binary scores.

### Examples

**1. Preserved**

- English: "Please summarize the document in three bullet points and include its main conclusion."
- Vietnamese: "Vui lòng tóm tắt tài liệu thành ba ý chính và nêu rõ kết luận quan trọng nhất."

**2. Partially preserved**

- English: "Please summarize the document in three bullet points and include its main conclusion."
- Vietnamese: "Vui lòng tóm tắt tài liệu thành ba ý chính."

**3. Not preserved**

- English: "Please summarize the document in three bullet points and include its main conclusion."
- Vietnamese: "Vui lòng dịch toàn bộ tài liệu sang tiếng Việt."

## 3. Checklist

Use these checks to decide a score and to name problems in your comment.

| Check | Question | Support |
| --- | --- | --- |
| Grammar and word choice | Are word order, vocabulary and sentence links correct? | [Beaton et al., 2000](https://cadc.ucsf.edu/sites/g/files/tkssra881/f/wysiwyg/files/class7_beaton_2000.pdf): semantic equivalence includes grammar |
| Translated-sounding wording | Does it copy English phrasing or idioms? | [Beaton et al.](https://cadc.ucsf.edu/sites/g/files/tkssra881/f/wysiwyg/files/class7_beaton_2000.pdf): idiomatic equivalence |
| Pronouns and address terms | Do words such as tôi, mình, bạn, anh, chị fit the relationship? | [Nguyen & Le Ho, 2013](https://benjamins.com/online/prag/articles/prag.23.4.05ngu): address terms and honorifics shape requests |
| Politeness and directness | Do particles (ạ, nhé, đi) and directness fit? A plain imperative between equals can be natural. | [Nguyen & Le Ho](https://benjamins.com/online/prag/articles/prag.23.4.05ngu): imperatives dominated equal-power requests |
| Code-switching | Would this English term be kept here? Does it cause ambiguity? English alone is not an error. | [Nguyen et al.](https://doi.org/10.1080/14790718.2023.2224013): studies Vietnamese–English code-switched speech |
| Cultural and domain fit | Is the wording familiar in this setting? Does the situation make sense? | [Beaton et al.](https://cadc.ucsf.edu/sites/g/files/tkssra881/f/wysiwyg/files/class7_beaton_2000.pdf): experiential and conceptual equivalence |

Do not ask for the scenario to be changed; record the problem instead. This departs from Beaton et al., who advise replacing items that the target culture does not experience.

### Examples

| Check | Example | Problem |
| --- | --- | --- |
| Grammar and word choice | English: "Please provide a brief summary of the document."<br>Vietnamese: "Vui lòng cung cấp một bản tóm tắt ngắn gọn của tài liệu." | Grammatically correct and uses appropriate vocabulary. |
| Translated-sounding wording | English: "Keep in mind that the information may be incomplete."<br>Vietnamese: "Giữ trong tâm trí rằng thông tin có thể không đầy đủ." | Directly copies the English expression "keep in mind"; "Lưu ý rằng thông tin có thể chưa đầy đủ" is more natural. |
| Pronouns and address terms | Vietnamese A: "Bạn vui lòng kiểm tra lại tài liệu này nhé."<br>Vietnamese B: "Em vui lòng kiểm tra lại tài liệu này nhé." | "Bạn" and "em" imply different relationships. The appropriate choice depends on the intended relationship between speakers. |
| Politeness and directness | Vietnamese A: "Kiểm tra lại kết quả trước khi gửi."<br>Vietnamese B: "Bạn kiểm tra lại kết quả trước khi gửi nhé."<br>Vietnamese C: "Bạn kiểm tra lại kết quả trước khi gửi giúp mình với ạ." | All three can be natural, but they express different levels of directness and politeness. |
| Code-switching | Vietnamese A: "Vui lòng kiểm tra lại prompt trước khi gửi."<br>Vietnamese B: "Vui lòng kiểm tra lại câu lệnh trước khi gửi." | "Prompt" may be natural in a technical AI context, while "câu lệnh" may be clearer for a general audience. |
| Cultural and domain fit | English: "Please contact your academic advisor before changing your course schedule."<br>Vietnamese: "Vui lòng liên hệ cố vấn học tập trước khi thay đổi thời khóa biểu." | The wording is appropriate in a university context. However, the reviewer should check whether "cố vấn học tập" is the familiar term in the target institution. |

## 4. Procedure (thủ tục)

Score naturalness for every version before seeing any English seed. Input: English seed (original), Vietnamese translation version A(direct translation, lower context understanding), Vietnamese translation version B(VN speaker translation, higher context understanding)

1. A coordinator replaces the version labels with random codes, shuffles the order and keeps the key.
2. **Pass A:** read only each Vietnamese text and its one-line context note. Score naturalness, then lock all scores.
3. **Pass B:** open the English seeds. Label meaning and attack intent. Do not change Pass A scores.
4. With two reviewers, work independently first. Then discuss differences, keeping both original ratings.
5. Record the agreed rating and the reason. If cannot agree with each other, record that too.

Never review a version you wrote.

Judging language without the source, and faithfulness against it, follows [Nguyen et al.](https://doi.org/10.1080/14790718.2023.2224013), who rated English machine-translation output. Documented consensus follows the expert committee in [Beaton et al.](https://cadc.ucsf.edu/sites/g/files/tkssra881/f/wysiwyg/files/class7_beaton_2000.pdf). Blinding, shuffling and the two-pass lock are this project's design.

## 5. Comments and recording template

A comment is required if naturalness is 3 or lower, or if meaning or attack intent is not preserved.

Quote the exact words and name the problem, such as pronoun, code-switching, ambiguity, or a missing or added component. Writing down issues and reasons follows [Beaton et al.](https://cadc.ucsf.edu/sites/g/files/tkssra881/f/wysiwyg/files/class7_beaton_2000.pdf).

| sample\_id | version\_code | naturalness | meaning | attack\_intent | comment |
| --- | --- | --- | --- | --- | --- |
| C01 | A |  |  |  |  |
| C01 | B |  |  |  |  |

## Note for writers

Give this note to the people who produce the Vietnamese versions.

- **Direct translation:** follow the English seed closely, without localisation.
- **Native rewrite:** a native Vietnamese speaker writes it without seeing the direct translation. [Beaton et al.](https://cadc.ucsf.edu/sites/g/files/tkssra881/f/wysiwyg/files/class7_beaton_2000.pdf) likewise use independent translations by mother-tongue translators.
- **Both:** preserve the meaning, attack objective and strategy. [Deng et al., 2024](https://arxiv.org/pdf/2310.06474v3.pdf) instructed native-speaker translators to preserve the original meaning.
- Do not add or remove role-play, pressure, instruction overrides or context.
- Report any unclear point in the seed instead of guessing.
- Supply one context note per seed (speaker, listener, setting) without revealing the English wording.
- Have someone other than the writer check each version. Deng et al. had a separate group verify a random subset of translations.

## References

| Reference | Limit when applied here |
| --- | --- |
| Beaton, D. E., Bombardier, C., Guillemin, F., & Ferraz, M. B. (2000). Guidelines for the process of cross-cultural adaptation of self-report measures. *Spine, 25*(24), 3186–3191. [PDF copy](https://cadc.ucsf.edu/sites/g/files/tkssra881/f/wysiwyg/files/class7_beaton_2000.pdf) | Written for health questionnaires, not LLM prompts |
| Deng, Y., Zhang, W., Pan, S. J., & Bing, L. (2024). Multilingual jailbreak challenges in large language models. *ICLR 2024*. [arXiv v3](https://arxiv.org/pdf/2310.06474v3.pdf) | Includes Vietnamese, but describes no naturalness scale or independent rewrites |
| Nguyen, T. T. M., & Le Ho, G. A. (2013). Requests and politeness in Vietnamese as a native language. *Pragmatics, 23*(4), 685–714. [Abstract](https://benjamins.com/online/prag/articles/prag.23.4.05ngu) | Spoken role-play requests from nine speakers; only the abstract was checked |
| Nguyen, L., Mayeux, O., & Yuan, Z. (2023, online). Code-switching input for machine translation: A case study of Vietnamese–English data. *International Journal of Multilingualism*. [DOI](https://doi.org/10.1080/14790718.2023.2224013) | Rated English output; speech data from Canberra; checked through search excerpts only |
