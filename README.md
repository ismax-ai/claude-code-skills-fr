# Catalogue complet des skills Claude, copies conformes

Cette branche contient **3771 skills** copiés à l'identique depuis leurs dépôts GitHub d'origine, le 2026-12-18.
Rien n'est traduit, coupé ni modifié : chaque dossier reprend fichier pour fichier le contenu du dépôt source, au commit indiqué dans `SOURCES.json` (avec l'empreinte SHA-256 de chaque fichier).

La liste des skills vient de l'annuaire [WikiSkill](https://www.wikiskill.fr) (3826 fiches relevées). Les skills appartiennent à leurs auteurs et restent sous leur licence d'origine : le fichier de licence de chaque dépôt est copié à la racine de son dossier (`<auteur>/<dépôt>/LICENSE`).

La bibliothèque en français, elle, reste sur la branche `main` (plugin `ismax-skills-fr`). Cette branche-ci n'est pas un plugin : elle sert de référence, et la page [claude-pour-les-debutants.fr/skills-claude-code-gratuits](https://claude-pour-les-debutants.fr/skills-claude-code-gratuits#catalogue) permet d'y chercher.

## Organisation

```
<auteur>/<dépôt>/LICENSE            licence du dépôt d'origine
<auteur>/<dépôt>/<chemin du skill>/  le dossier du skill, tel quel
SOURCES.json                         provenance de chaque skill (source, commit, licence, fichiers et SHA-256)
```

Un skill situé à la racine de son dépôt est rangé dans `<auteur>/<dépôt>/_racine/`.

## Skills non republiés (55)

Ces skills sont référencés dans `SOURCES.json` mais leurs fichiers ne sont pas copiés ici : leur licence ne permet pas de les redistribuer, ou leur dossier n'existe plus à l'adresse indiquée. Utilise le lien vers la source.

| Skill | Source | Raison |
|---|---|---|
| seo-ahrefs | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/extensions/ahrefs/skills/seo-ahrefs) | copie absente |
| seo-profound | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/extensions/profound/skills/seo-profound) | copie absente |
| seo-seranking | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/extensions/seranking/skills/seo-seranking) | copie absente |
| nim-benchmark | [NVIDIA/skills](https://github.com/NVIDIA/skills/tree/main/skills/nim-benchmark) | contient des exemples de clés secrètes, bloqués par la protection de GitHub |
| paidf-cosmos-predict | [NVIDIA/skills](https://github.com/NVIDIA/skills/tree/main/skills/paidf-cosmos-predict) | copie absente |
| skill-card-generator | [NVIDIA/skills](https://github.com/NVIDIA/skills/tree/main/skills/skill-card-generator) | contient des exemples de clés secrètes, bloqués par la protection de GitHub |
| data-leakage-detection | [Tencent/AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard/tree/main/agent-scan/agent_scan/prompt/skills/data-leakage-detection) | contient des exemples de clés secrètes, bloqués par la protection de GitHub |
| hardcoded-secret-detection | [Tencent/AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard/tree/main/agent-scan/agent_scan/prompt/skills/hardcoded-secret-detection) | contient des exemples de clés secrètes, bloqués par la protection de GitHub |
| angular-developer | [angular/skills](https://github.com/angular/skills/tree/main/angular-developer) | aucune licence déclarée |
| angular-new-app | [angular/skills](https://github.com/angular/skills/tree/main/angular-new-app) | aucune licence déclarée |
| doc-coauthoring | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring) | aucune licence déclarée |
| terraform-skill | [antonbabenko/terraform-skill](https://github.com/antonbabenko/terraform-skill/tree/master/skills/terraform-skill) | contient des exemples de clés secrètes, bloqués par la protection de GitHub |
| loki-mode | [asklokesh/loki-mode](https://github.com/asklokesh/loki-mode/tree/main/) | licence restrictive dans le dossier : vendor/autonomi-verify/LICENSE |
| merge-risk | [e2e-inc/e2e](https://github.com/e2e-inc/e2e/tree/main/.dev/skills/merge-risk) | copie absente |
| migrate-to-e2e | [e2e-inc/e2e](https://github.com/e2e-inc/e2e/tree/main/plugins/e2e/skills/migrate-to-e2e) | copie absente |
| verify | [e2e-inc/e2e](https://github.com/e2e-inc/e2e/tree/main/.dev/skills/verify) | copie absente |
| seo-suite | [everyinfra/seo-skills](https://github.com/everyinfra/seo-skills/tree/main/skills/seo-suite) | contient des exemples de clés secrètes, bloqués par la protection de GitHub |
| document-skills | [foryourhealth111-pixel/Vibe-Skills](https://github.com/foryourhealth111-pixel/Vibe-Skills/tree/main/bundled/skills/document-skills) | licence restrictive dans le dossier : docx/LICENSE.txt |
| docx | [foryourhealth111-pixel/Vibe-Skills](https://github.com/foryourhealth111-pixel/Vibe-Skills/tree/main/bundled/skills/docx) | licence restrictive dans le dossier : LICENSE.txt |
| docx | [foryourhealth111-pixel/Vibe-Skills](https://github.com/foryourhealth111-pixel/Vibe-Skills/tree/main/bundled/skills/document-skills/docx) | licence restrictive dans le dossier : LICENSE.txt |
| pdf | [foryourhealth111-pixel/Vibe-Skills](https://github.com/foryourhealth111-pixel/Vibe-Skills/tree/main/bundled/skills/document-skills/pdf) | licence restrictive dans le dossier : LICENSE.txt |
| pptx | [foryourhealth111-pixel/Vibe-Skills](https://github.com/foryourhealth111-pixel/Vibe-Skills/tree/main/bundled/skills/document-skills/pptx) | licence restrictive dans le dossier : LICENSE.txt |
| vibe | [foryourhealth111-pixel/Vibe-Skills](https://github.com/foryourhealth111-pixel/Vibe-Skills/tree/main/) | licence restrictive dans le dossier : bundled/skills/docx/LICENSE.txt |
| xlsx | [foryourhealth111-pixel/Vibe-Skills](https://github.com/foryourhealth111-pixel/Vibe-Skills/tree/main/bundled/skills/xlsx) | licence restrictive dans le dossier : LICENSE.txt |
| chief-of-staff | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/in-progress/chief-of-staff) | copie absente |
| setup-pre-commit | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/misc/setup-pre-commit) | copie absente |
| context-engineering-collection | [muratcankoylan/Agent-Skills-for-Context-Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/tree/main/) | contient des exemples de clés secrètes, bloqués par la protection de GitHub |
| ad-angle-multiplier | [realkimbarrett/advertising-skills](https://github.com/realkimbarrett/advertising-skills/tree/main/skills/operator-os/ad-angle-multiplier) | aucune licence déclarée |
| avatar-extraction | [realkimbarrett/advertising-skills](https://github.com/realkimbarrett/advertising-skills/tree/main/skills/foundations/avatar-extraction) | aucune licence déclarée |
| conversion-path-builder | [realkimbarrett/advertising-skills](https://github.com/realkimbarrett/advertising-skills/tree/main/skills/operator-os/conversion-path-builder) | aucune licence déclarée |
| headline-matrix | [realkimbarrett/advertising-skills](https://github.com/realkimbarrett/advertising-skills/tree/main/skills/copy-chief/headline-matrix) | aucune licence déclarée |
| mechanism-builder | [realkimbarrett/advertising-skills](https://github.com/realkimbarrett/advertising-skills/tree/main/skills/copy-chief/mechanism-builder) | aucune licence déclarée |
| objection-crusher | [realkimbarrett/advertising-skills](https://github.com/realkimbarrett/advertising-skills/tree/main/skills/copy-chief/objection-crusher) | aucune licence déclarée |
| offer-extraction | [realkimbarrett/advertising-skills](https://github.com/realkimbarrett/advertising-skills/tree/main/skills/foundations/offer-extraction) | aucune licence déclarée |
| schwartz-awareness-mapper | [realkimbarrett/advertising-skills](https://github.com/realkimbarrett/advertising-skills/tree/main/skills/copy-chief/schwartz-awareness-mapper) | aucune licence déclarée |
| firebase-apk-scanner | [trailofbits/skills](https://github.com/trailofbits/skills/tree/main/plugins/firebase-apk-scanner/skills/firebase-apk-scanner) | contient des exemples de clés secrètes, bloqués par la protection de GitHub |
| deploy-to-vercel | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills/tree/main/skills/deploy-to-vercel) | aucune licence déclarée |
| vercel-cli-with-tokens | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills/tree/main/skills/vercel-cli-with-tokens) | aucune licence déclarée |
| vercel-composition-patterns | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills/tree/main/skills/composition-patterns) | aucune licence déclarée |
| vercel-optimize | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills/tree/main/skills/vercel-optimize) | aucune licence déclarée |
| vercel-react-best-practices | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices) | aucune licence déclarée |
| vercel-react-native-skills | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-native-skills) | aucune licence déclarée |
| vercel-react-view-transitions | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-view-transitions) | aucune licence déclarée |
| web-design-guidelines | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines) | aucune licence déclarée |
| writing-guidelines | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills/tree/main/skills/writing-guidelines) | aucune licence déclarée |
| deja-vu | [vshulcz/deja-vu](https://github.com/vshulcz/deja-vu/tree/main/) | contient des exemples de clés secrètes, bloqués par la protection de GitHub |
| gha | [ykdojo/claude-code-tips](https://github.com/ykdojo/claude-code-tips/tree/main/skills/gha) | aucune licence déclarée |
| half-clone | [ykdojo/claude-code-tips](https://github.com/ykdojo/claude-code-tips/tree/main/skills/half-clone) | aucune licence déclarée |
| handoff | [ykdojo/claude-code-tips](https://github.com/ykdojo/claude-code-tips/tree/main/skills/handoff) | aucune licence déclarée |
| hn-summarize | [ykdojo/claude-code-tips](https://github.com/ykdojo/claude-code-tips/tree/main/skills/hn-summarize) | aucune licence déclarée |
| private-github-search | [ykdojo/claude-code-tips](https://github.com/ykdojo/claude-code-tips/tree/main/skills/private-github-search) | aucune licence déclarée |
| quarter-clone | [ykdojo/claude-code-tips](https://github.com/ykdojo/claude-code-tips/tree/main/skills/quarter-clone) | aucune licence déclarée |
| reddit-fetch | [ykdojo/claude-code-tips](https://github.com/ykdojo/claude-code-tips/tree/main/skills/reddit-fetch) | aucune licence déclarée |
| review-claudemd | [ykdojo/claude-code-tips](https://github.com/ykdojo/claude-code-tips/tree/main/skills/review-claudemd) | aucune licence déclarée |
| version-check | [ykdojo/claude-code-tips](https://github.com/ykdojo/claude-code-tips/tree/main/skills/version-check) | aucune licence déclarée |

## Dépôts d'origine (101)

| Dépôt | Skills |
|---|---|
| [NVIDIA/skills](https://github.com/NVIDIA/skills) | 557 |
| [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | 276 |
| [foryourhealth111-pixel/Vibe-Skills](https://github.com/foryourhealth111-pixel/Vibe-Skills) | 235 |
| [mims-harvard/ToolUniverse](https://github.com/mims-harvard/ToolUniverse) | 232 |
| [google/skills](https://github.com/google/skills) | 230 |
| [cbrock84/headcount](https://github.com/cbrock84/headcount) | 181 |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 177 |
| [aaron-he-zhu/aaron-marketing-skills](https://github.com/aaron-he-zhu/aaron-marketing-skills) | 120 |
| [nexscope-ai/eCommerce-Skills](https://github.com/nexscope-ai/eCommerce-Skills) | 120 |
| [wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) | 114 |
| [browser-act/skills](https://github.com/browser-act/skills) | 102 |
| [Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs) | 98 |
| [deanpeters/Product-Manager-Skills](https://github.com/deanpeters/Product-Manager-Skills) | 97 |
| [trailofbits/skills](https://github.com/trailofbits/skills) | 97 |
| [phuryn/pm-skills](https://github.com/phuryn/pm-skills) | 72 |
| [NeoLabHQ/context-engineering-kit](https://github.com/NeoLabHQ/context-engineering-kit) | 68 |
| [first-fluke/oh-my-agent](https://github.com/first-fluke/oh-my-agent) | 61 |
| [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | 58 |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | 53 |
| [nowork-studio/notfair-plugin](https://github.com/nowork-studio/notfair-plugin) | 46 |
| [appeeky/aso-skills](https://github.com/appeeky/aso-skills) | 40 |
| [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | 40 |
| [mattpocock/skills](https://github.com/mattpocock/skills) | 38 |
| [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | 32 |
| [Illyism/seo-skills](https://github.com/Illyism/seo-skills) | 32 |
| [anthropics/claude-plugins-community](https://github.com/anthropics/claude-plugins-community) | 32 |
| [tjboudreaux/cc-thinking-skills](https://github.com/tjboudreaux/cc-thinking-skills) | 28 |
| [everyinfra/everyinfra-agent-plugins](https://github.com/everyinfra/everyinfra-agent-plugins) | 27 |
| [expo/skills](https://github.com/expo/skills) | 25 |
| [muratcankoylan/Agent-Skills-for-Context-Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering) | 25 |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | 23 |
| [Paramchoudhary/ResumeSkills](https://github.com/Paramchoudhary/ResumeSkills) | 22 |
| [yang0/handraw-style](https://github.com/yang0/handraw-style) | 22 |
| [mvanhorn/cli-printing-press](https://github.com/mvanhorn/cli-printing-press) | 20 |
| [dreammis/social-auto-upload](https://github.com/dreammis/social-auto-upload) | 19 |
| [redhat-et/ripwire](https://github.com/redhat-et/ripwire) | 19 |
| [Tencent/AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard) | 18 |
| [anthropics/skills](https://github.com/anthropics/skills) | 18 |
| [DeadInternetStudios/100x-engineer-skill](https://github.com/DeadInternetStudios/100x-engineer-skill) | 15 |
| [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) | 15 |
| [obra/superpowers](https://github.com/obra/superpowers) | 15 |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 14 |
| [CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills) | 13 |
| [ScrapeCreators/social-media-research-skills](https://github.com/ScrapeCreators/social-media-research-skills) | 13 |
| [TencentEdgeOne/edgeone-makers-tools](https://github.com/TencentEdgeOne/edgeone-makers-tools) | 13 |
| [sergebulaev/linkedin-skills](https://github.com/sergebulaev/linkedin-skills) | 13 |
| [Simon-He95/markstream-vue](https://github.com/Simon-He95/markstream-vue) | 12 |
| [KhazP/vibe-coding-prompt-template](https://github.com/KhazP/vibe-coding-prompt-template) | 11 |
| [ReScienceLab/opc-skills](https://github.com/ReScienceLab/opc-skills) | 11 |
| [aklofas/kicad-happy](https://github.com/aklofas/kicad-happy) | 11 |
| [mcollina/skills](https://github.com/mcollina/skills) | 11 |
| [e2e-inc/e2e](https://github.com/e2e-inc/e2e) | 10 |
| [Egonex-AI/Understand-Anything](https://github.com/Egonex-AI/Understand-Anything) | 9 |
| [mhattingpete/claude-skills-marketplace](https://github.com/mhattingpete/claude-skills-marketplace) | 8 |
| [rampstackco/claude-skills](https://github.com/rampstackco/claude-skills) | 8 |
| [morluto/rea](https://github.com/morluto/rea) | 7 |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 7 |
| [Nanako0129/sepia](https://github.com/Nanako0129/sepia) | 6 |
| [tt-a1i/archify](https://github.com/tt-a1i/archify) | 6 |
| [anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks) | 4 |
| [career-ops-hq/career-ops](https://github.com/career-ops-hq/career-ops) | 4 |
| [tw93/Mole](https://github.com/tw93/Mole) | 4 |
| [vshulcz/deja-vu](https://github.com/vshulcz/deja-vu) | 4 |
| [HUANGCHIHHUNGLeo/claude-real-video](https://github.com/HUANGCHIHHUNGLeo/claude-real-video) | 3 |
| [makenotion/claude-code-notion-plugin](https://github.com/makenotion/claude-code-notion-plugin) | 3 |
| [wiltodelta/remove-ai-watermarks](https://github.com/wiltodelta/remove-ai-watermarks) | 3 |
| [zhuyansen/new-term-radar](https://github.com/zhuyansen/new-term-radar) | 3 |
| [AvdLee/SwiftUI-Agent-Skill](https://github.com/AvdLee/SwiftUI-Agent-Skill) | 2 |
| [VoltAgent/voltagent](https://github.com/VoltAgent/voltagent) | 2 |
| [asklokesh/loki-mode](https://github.com/asklokesh/loki-mode) | 2 |
| [chrisryugj/kordoc](https://github.com/chrisryugj/kordoc) | 2 |
| [oil-oil/oil-ui](https://github.com/oil-oil/oil-ui) | 2 |
| [yusufkaraaslan/Skill_Seekers](https://github.com/yusufkaraaslan/Skill_Seekers) | 2 |
| [yvgude/lean-ctx](https://github.com/yvgude/lean-ctx) | 2 |
| [EricJujianZou/rederive](https://github.com/EricJujianZou/rederive) | 1 |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 1 |
| [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | 1 |
| [QingYunA/answer-me-with-html](https://github.com/QingYunA/answer-me-with-html) | 1 |
| [alexgaoth/awesome-reverse-engineered](https://github.com/alexgaoth/awesome-reverse-engineered) | 1 |
| [alonw0/web-asset-generator](https://github.com/alonw0/web-asset-generator) | 1 |
| [anthropics/claude-agent-sdk-python](https://github.com/anthropics/claude-agent-sdk-python) | 1 |
| [antvis/AVA](https://github.com/antvis/AVA) | 1 |
| [anysearch-ai/anysearch-skill](https://github.com/anysearch-ai/anysearch-skill) | 1 |
| [blader/humanizer](https://github.com/blader/humanizer) | 1 |
| [c2g-dev/city2graph](https://github.com/c2g-dev/city2graph) | 1 |
| [caru-ini/stack-diagram](https://github.com/caru-ini/stack-diagram) | 1 |
| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 1 |
| [cocoindex-io/cocoindex-code](https://github.com/cocoindex-io/cocoindex-code) | 1 |
| [conorluddy/ios-simulator-skill](https://github.com/conorluddy/ios-simulator-skill) | 1 |
| [deusyu/translate-book](https://github.com/deusyu/translate-book) | 1 |
| [eatmoreduck/boss-zhipin-scraper](https://github.com/eatmoreduck/boss-zhipin-scraper) | 1 |
| [fujibee/agmsg](https://github.com/fujibee/agmsg) | 1 |
| [goodnight000/api-anything](https://github.com/goodnight000/api-anything) | 1 |
| [lackeyjb/playwright-skill](https://github.com/lackeyjb/playwright-skill) | 1 |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 1 |
| [op7418/Youtube-clipper-skill](https://github.com/op7418/Youtube-clipper-skill) | 1 |
| [openqodex/openqodex](https://github.com/openqodex/openqodex) | 1 |
| [rebelytics/one-skill-to-rule-them-all](https://github.com/rebelytics/one-skill-to-rule-them-all) | 1 |
| [sanjay3290/ai-skills](https://github.com/sanjay3290/ai-skills) | 1 |
| [wshuyi/x-article-publisher-skill](https://github.com/wshuyi/x-article-publisher-skill) | 1 |
| [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) | 1 |
