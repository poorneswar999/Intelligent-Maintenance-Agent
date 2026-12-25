# Assumptions
- One complaint describes one primary issue and is written mainly in English.
- Category follows the most likely faulty part. Overheating with no electrical cause stated is Mechanical.
- Vague complaints with no sign of danger or stoppage are Unknown and Medium, so they are followed up.
- Priority is judged from safety, downtime, production impact and severity, not category.
- `requires_inspection` is true for High priority or when hazard words (spark, smoke, fire, burn, shock, explode) appear. It may over-flag ("no smoke"), which is preferred to missing a risk. It is computed on read, not stored.
- New records have status `Open`. Status editing is out of scope.
- The app runs locally for trusted users. It never makes or executes repair decisions.
