# Axion Product Plan (Self-Improvement App)

## 1. Product Vision
Build a focused self-improvement app that helps users:
- set meaningful goals,
- execute daily habits,
- reflect with journal entries,
- and review progress weekly.

Primary outcome: users feel clear on what to do today and can measure real improvement over time.

## 2. Target User
- Primary: self-improvement focused users (school-project context, personal use).
- Secondary: users who want one place for planning + execution + reflection.

Core user problem: current tools are fragmented (notes in one app, tasks in another, habit tracker elsewhere).

## 3. Product Principles
- Keep daily usage under 5 minutes for check-ins.
- Prioritize consistency over complexity.
- Show progress trends, not just raw data.
- Guide users into weekly reflection loops.
- Keep a balanced planning system with extra weight on the daily plan.
- Use a motivational tone across copy and UI.

## 4. MVP Scope (V1)
### 4.1 Goals Module
- Create goals with: title, category, target date, measurable metric, status.
- Break goals into milestones.
- Weekly progress update (% complete + short note).

### 4.2 Habits Module
- Create daily or weekly habits.
- Mark habit completion by day.
- Track streak and completion rate.

### 4.3 Journal Module
- Daily entry with mood, wins, blockers, lessons.
- Prompted reflection templates (quick mode + full mode).
- Link entry to goal/habit context.

### 4.4 Dashboard Module
- Today view: top goals, habits due, quick journal prompt.
- Weekly scorecard: habit consistency, goal progress, reflection count.
- Insight card: simple trend (e.g., "days with journaling correlate with better habit completion").

### 4.5 Out of Scope for V1 (Planned Later)
- Gym module.
- Diet module.
- Finance module.
- AI-generated summaries/coaching.
- Social/accountability features.

## 5. Suggested Data Model (Django)
- `Goal`: user, title, category, metric_name, target_value, current_value, target_date, status, created_at.
- `GoalMilestone`: goal, title, due_date, completed_at.
- `Habit`: user, name, frequency, target_per_week, created_at, archived_at.
- `HabitEntry`: habit, date, completed, note.
- `JournalEntry`: user, date, mood, wins_text, blockers_text, lessons_text, free_text.
- `WeeklyReview`: user, week_start, summary, next_week_focus.

## 6. UX Flow
1. Onboarding: user defines top 1-3 goals + 2-5 habits.
2. Daily flow: open dashboard -> check habits -> quick journal note.
3. Weekly flow: app prompts review every Sunday evening.

## 7. Implementation Roadmap
### Phase 1: Foundation (1 week)
- Register all apps in `INSTALLED_APPS`.
- Add URL routing per module.
- Build and migrate base models.
- Seed admin forms for fast internal testing.
- Configure required auth using Django username/password (no email verification).

### Phase 2: Core CRUD + Daily Usage (1-2 weeks)
- Goal CRUD + milestone CRUD.
- Habit CRUD + daily check-in interaction.
- Journal entry create/read views.
- Basic dashboard aggregations.

### Phase 3: Review + Insights (1 week)
- Weekly review workflow.
- Streaks, completion rates, and trend cards.
- Lightweight notifications/reminders.

### Phase 4: Polish (1 week)
- Improved onboarding flow.
- Better empty states and guidance copy.
- Strong mobile-first refinements (Tailwind CSS-based).
- Performance pass and test hardening.

## 8. Quality and Testing
- Unit tests for model logic (streaks, completion rates, weekly aggregation).
- Integration tests for critical flows (onboarding, habit check-in, weekly review).
- Smoke tests for dashboard rendering.

## 9. Metrics to Track
- D1/D7 retention.
- Daily active users.
- Average habits completed per user/week.
- Weekly review completion rate.
- Goal completion rate (30/60/90 days).

## 10. Key Risks
- Too much friction during daily check-ins.
- Overly complex setup causing onboarding drop-off.
- Weak insight quality reducing long-term retention.

Mitigation:
- Keep quick actions one tap/click.
- Start with opinionated defaults.
- Release simple but clear insights first; iterate with real usage data.

## 11. Questions to Finalize Before Build
1. Reminder policy is still open: no reminders, in-app only, or email/push?

## 12. Immediate Next Build Tasks
1. Enable all domain apps in Django settings.
2. Configure Django auth flow (signup/login/logout) with username/password only.
3. Define and migrate complete models for goals/journal/habit entries.
4. Add module URLs + base list/create pages.
5. Build dashboard query layer and wire a first functional dashboard screen.
