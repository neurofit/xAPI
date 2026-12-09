neuroFit xAPI profile
version: v0

## Verbs
Convention is that verbs are few, generic, reusable, and all past tense:
- Attended
- Completed

In v0, the verbs are attended and completed.

## Object
An object is a required element of an xAPI statement that accepts:
- Activity
- Agent
- Group
- StatementRef
- SubStatement

In v0, lifestyle wellness activities (object/LWA.json, object/CF.json) are typed as lifestyle wellness activity. Each one also has an LWA category extension (extension/extensions.json) that gives one of the five categories of the neuroFit modified activity questionnaire:
- Social
- Physical
- Mental
- Hobbies, tasks, and skills
- Media

The categories are activity types narrower than lifestyle wellness activity (nf:type/LWA/social, etc.).

Exposures (e.g., sleep loss) are typed as exposure.

Human factors from the DoD Human Factors Analysis and Classification System (e.g., fatigue, PC307) are typed as HFACS code.

Surveys (object/surveys.json; e.g., NASA-TLX, MRS-15) are typed as survey.

Activity ids follow the pattern nf:activity/FOLDER/slug, where slugs are lowercase words joined by hyphens (e.g., nf:activity/LWA/watching-tv).

## Building the profile
Concepts are edited in their own files (verb/, type/, extension/, object/). Before each push, run `python build_profile.py`: it copies every concept into the "concepts" array of profile.json, so the published profile is complete. Edit only the top part of profile.json (labels, author, versions); the concepts array is overwritten on each build.
# Standards
This project uses W3C standards: 
- W3 ID
  - w3id.org
- JSON-LD 1.1 (2020, w3.org/TR/json-ld11) that allows profile, path expansion
  - json-ld.org/playground
- SKOS, the vocabulary for glossaries and controlled terms
  - inScheme
  - prefLabel
  - definition
  - exactMatch
- DoW's ADL (advanced distributed learning), vocabulary profile
  - https://adlnet.github.io/
  - github.com/adlnet/xapi-authored-profiles
- ILER (individual longitudinal exposure record)  / DOEHRS - IH
  - https://health.mil/iler
- VA Public Health Exposure Topics A-Z
  - https://www.publichealth.va.gov/exposures/topics
- Exposure Ontology (ExO)
  - Root classes: event, stressor, receptor, outcome
  - https://obofoundry.org/ontology/exo

# To Do
- Move CF.json