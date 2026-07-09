# Manus.ai Handoff — Independent Music Platform Feature Expansion

## Project Goal

Upgrade the existing music platform into an independent music operating system that works like a combination of iTunes, Spotify, a label dashboard, and an asset-management system.

The platform should allow artists, managers, executives, producers, engineers, publicists, and administrators to control music assets, releases, analytics, monetization, ownership data, and broadcast/airplay intelligence from one secure system.

This is not just a streaming app. The goal is to create a full music-business control center where the artist and team maintain control over the catalog, metadata, releases, rights, promotional assets, and revenue activity.

---

## Core Platform Vision

Build the platform around two major experiences:

### 1. Public Listener Experience

This side should feel similar to iTunes, Spotify, Apple Music, Audiomack, or SoundCloud, but independently controlled.

Core features:

- Artist profiles
- Single, EP, album, and video pages
- Music streaming player
- Playlists
- Search and discovery
- Digital purchases and downloads
- Fan accounts
- Artist following
- Exclusive releases
- Merch/event links
- Smart links
- Optional subscriptions or memberships

### 2. Private Industry Dashboard

This is the business-control layer for artists, managers, labels, executives, producers, engineers, and admins.

Core features:

- Catalog asset vault
- Upload and release builder
- Metadata management
- Rights and ownership tracking
- Splits and credit management
- Contract/document storage
- Approval workflows
- Executive review dashboard
- Streaming analytics
- Sales analytics
- Broadcast/airplay intelligence
- Marketing campaign tracking
- Distribution export readiness

---

## Main User Roles

Implement role-based permissions throughout the platform.

### Super Admin

Full platform control.

Permissions:

- Manage all users
- Manage all artists
- Manage all releases
- Edit/delete assets
- Manage payment settings
- Manage global platform settings
- Override approval workflows
- View all analytics
- Create/edit roles and permissions

### Executive

High-level catalog, release, and performance oversight.

Permissions:

- View all assigned artists
- View catalog performance
- Approve or reject releases
- View revenue reports
- View contracts and ownership data
- View campaign status
- View broadcast/airplay reports
- Assign managers or team members

### Manager

Day-to-day artist and release management.

Permissions:

- Create and edit artist releases
- Upload music assets
- Upload promotional assets
- Manage release dates
- Manage artist profile data
- View analytics
- Upload contracts
- Submit releases for approval
- Manage campaign tasks
- Invite approved collaborators

### Artist

Creative owner/user of the catalog.

Permissions:

- Upload songs, videos, images, and lyrics
- View own catalog
- View own analytics
- Create draft releases
- Submit releases to manager/admin
- Review credits and splits
- Approve splits if required
- Manage public profile content

### Producer

Contributor with limited project access.

Permissions:

- Upload stems, beats, session files, and production notes
- View selected songs/projects only
- Add producer credits
- Review split information if invited
- Cannot publish or delete releases

### Engineer

Technical audio asset contributor.

Permissions:

- Upload masters, clean versions, instrumentals, a cappellas, stems, and alternate mixes
- Add mix/master notes
- View assigned projects only
- Cannot publish or delete releases

### Publicist / Marketing Team

Promotional access only.

Permissions:

- View approved press assets
- Download approved artwork, bios, photos, and EPK materials
- Manage campaign assets if allowed
- View campaign performance if allowed
- Cannot access contracts, splits, or private financial data unless assigned

### Fan / Listener

Public-facing account.

Permissions:

- Stream music
- Purchase music if enabled
- Download purchased assets
- Follow artists
- Create playlists
- Save favorites
- Subscribe to artist memberships if enabled

---

## Feature Module 1 — Catalog Asset Vault

Create a secure catalog vault where every song, album, video, and project has a complete asset folder.

### Song-Level Asset Requirements

Each song should support the following assets:

- WAV master
- MP3 preview file
- Clean version
- Explicit version
- Instrumental
- A cappella
- Stems
- Dolby/Spatial version, if available
- Cover art
- Lyric file
- Music video
- Visualizer
- Promo clips
- Behind-the-scenes assets
- Social media clips
- Press photos
- Contract files
- Split sheets
- Producer agreements
- Licensing notes

### Metadata Fields

Each song should include:

- Song title
- Artist name
- Featured artists
- Producer name
- Writers
- Composers
- Engineers
- Label
- Publisher
- Genre
- Subgenre
- Mood
- BPM
- Key
- Language
- Explicit/clean status
- Release date
- Recording date
- ISRC
- UPC, if tied to a release
- Copyright year
- Master owner
- Publishing owner
- Territory availability
- Lyrics
- Credits
- Notes

### Album/Project-Level Metadata

Each album, EP, or project should include:

- Project title
- Artist
- Release type: single, EP, album, deluxe, compilation, video, exclusive drop
- UPC
- Release date
- Pre-save date
- Cover art
- Tracklist
- Label
- Copyright line
- Publishing line
- Description
- Genre
- Tags
- Release status
- Approval status

---

## Feature Module 2 — Release Builder

Build a release creation workflow similar to distributor/DSP release systems.

### Release Types

Support:

- Single
- EP
- Album
- Deluxe album
- Compilation
- Music video
- Visualizer
- Private release
- Fan-exclusive release
- Paid download
- Subscription-only drop

### Release Workflow

Use the following release stages:

1. Draft
2. Metadata Review
3. Asset Review
4. Rights/Splits Review
5. Manager Approval
6. Executive Approval
7. Scheduled
8. Live
9. Archived
10. Rejected / Revision Required

### Release Builder Steps

The release builder should guide the user through:

1. Select artist
2. Select release type
3. Upload or select songs from catalog vault
4. Upload cover art
5. Enter metadata
6. Add credits
7. Add ownership/split data
8. Set release territories
9. Set monetization type
10. Set public/private visibility
11. Set release date and time
12. Submit for review
13. Approve and schedule
14. Publish

### Approval Logic

A release should not go live unless required fields are complete.

Required checks:

- Audio file uploaded
- Cover art uploaded
- Artist assigned
- Title entered
- Release date set
- Credits completed
- Explicit/clean status selected
- Rights ownership entered
- Split sheet uploaded or confirmed
- Manager or executive approval completed, depending on account settings

---

## Feature Module 3 — Role-Based Access Control

Add granular permissions so each role sees only what they need.

### Permission Categories

Create permission controls for:

- View catalog
- Upload assets
- Edit metadata
- Delete assets
- Create release
- Approve release
- Publish release
- View contracts
- Upload contracts
- View splits
- Edit splits
- View financials
- View analytics
- Manage users
- Manage artist profile
- Manage public page
- Manage campaigns
- Download files
- Export reports

### Team Assignment

Users should be assigned at one of these levels:

- Platform-wide
- Label-wide
- Artist-specific
- Project-specific
- Song-specific

This allows a producer, engineer, or publicist to access only the projects they are involved in.

---

## Feature Module 4 — Rights, Splits, and Ownership System

Create a built-in ownership and rights management area for each song and release.

### Required Fields

Each song should include:

- Master owner
- Publishing owner
- Writers
- Writer percentages
- Producers
- Producer percentages
- Featured artists
- Featured artist percentages, if applicable
- Label share
- Artist share
- Manager share, if applicable
- Publisher share
- Agreement uploads
- Split confirmation status
- Dispute flag
- Notes

### Split Approval Flow

Add a split confirmation workflow:

1. Manager enters split details
2. Contributors receive review access
3. Contributors approve or dispute
4. Manager resolves disputes
5. Executive/admin locks split sheet
6. Locked splits are used for reporting

### Dispute Handling

If a contributor disputes a split:

- Mark song/release as `Split Disputed`
- Prevent public release if required by platform settings
- Notify manager and executive
- Allow notes and document upload
- Maintain audit trail

---

## Feature Module 5 — Streaming and Public Playback

Add or expand a public streaming experience.

### Listener Features

- Stream songs
- Stream albums
- Stream playlists
- Save favorites
- Follow artists
- View artist pages
- View release pages
- Share links
- Watch music videos
- View lyrics
- Create personal playlists

### Player Features

- Play/pause
- Next/previous
- Queue
- Repeat
- Shuffle
- Volume
- Progress bar
- Song metadata display
- Cover art display
- Artist link
- Album/release link

### Stream Tracking

Track:

- Play count
- Unique listeners
- Completed plays
- Skips
- Average listen duration
- Repeat listens
- Location, if available and compliant
- Device type
- Referral source
- Playlist source
- Fan account ID, if logged in

---

## Feature Module 6 — iTunes-Style Sales and Downloads

Add digital sales alongside streaming.

### Product Types

Support purchases for:

- Single download
- Album download
- Music video download
- Instrumental license
- Stem pack
- Exclusive fan bundle
- Deluxe digital package
- Limited-time drop

### Payment Features

- Stripe or payment gateway integration
- Purchase history
- Download permissions
- Expiring or permanent download links
- Tax-ready sales reports
- Refund handling
- Revenue dashboard

### Download Rules

Each asset should have a download permission setting:

- Stream only
- Free download
- Paid download
- Private team download
- Subscription-only download
- Admin-only download

---

## Feature Module 7 — Artist, Manager, and Executive Dashboards

### Artist Dashboard

Show:

- Total streams
- Top songs
- Recent uploads
- Upcoming releases
- Pending approvals
- Fan growth
- Sales
- Download activity
- Broadcast/airplay activity
- Profile views

### Manager Dashboard

Show:

- Assigned artists
- Pending releases
- Approval checklist
- Missing metadata
- Split disputes
- Campaign status
- Revenue summary
- Asset completion status
- Performance by artist

### Executive Dashboard

Show:

- All assigned artists
- Total platform streams
- Total sales
- Top-performing releases
- Upcoming releases
- Delayed approvals
- Revenue by artist/project
- Broadcast/airplay reports
- Catalog risk alerts
- Contract/split issues
- Marketing campaign status

---

## Feature Module 8 — Broadcast / Airplay Intelligence

Do not call this feature “BDS” unless the platform has an official license to use that brand/data. Use neutral naming such as:

- Airplay Monitor
- Broadcast Tracker
- Radio Spin Dashboard
- Verified Airplay Intelligence
- Music Signal Tracker

### Airplay Tracking Goals

Track when platform songs are played on:

- Terrestrial radio
- Internet radio
- College radio
- Podcasts
- DJ mixes
- Streaming radio
- Curated digital stations

### Data Options

Build this with one or more approaches:

1. Licensed third-party airplay data
2. Audio fingerprint monitoring
3. Manual station reporting
4. Campaign partner uploads
5. Hybrid reporting system

### Airplay Data Fields

Each detected or reported spin should include:

- Song ID
- Artist ID
- Station name
- Station type
- City/market
- Country
- Date played
- Time played
- Duration detected
- Detection confidence score
- Source: licensed/manual/fingerprint/import
- Estimated audience, if available
- Campaign ID, if tied to promotion

### Audio Fingerprinting Workflow

If building an internal monitoring system:

1. Generate fingerprint from uploaded master audio
2. Monitor approved radio/internet streams
3. Compare live stream audio to fingerprint database
4. Log match with confidence score
5. Store station, timestamp, and market data
6. Display in dashboard
7. Generate weekly/monthly reports

### Airplay Dashboard

Show:

- Total spins
- Spins by station
- Spins by market
- Spins by day/week/month
- First detected spin
- Most active stations
- Campaign performance
- Exportable airplay report

---

## Feature Module 9 — Analytics and Reporting

Build analytics around catalog performance, sales, fans, campaigns, and airplay.

### Streaming Analytics

Track:

- Total streams
- Unique listeners
- Completion rate
- Skip rate
- Saves/favorites
- Playlist adds
- Repeat listens
- Top cities
- Top countries
- Device types
- Referral sources

### Sales Analytics

Track:

- Total revenue
- Revenue by artist
- Revenue by release
- Revenue by song
- Downloads sold
- Refunds
- Net revenue
- Payment status

### Campaign Analytics

Track:

- Smart link clicks
- QR scans
- Ad campaign sources
- Pre-save activity
- Email campaign performance
- Social media campaign assets
- Conversion rate

### Executive Reports

Add exportable reports:

- Artist performance report
- Release performance report
- Catalog report
- Revenue report
- Airplay report
- Split/ownership report
- Asset completion report

Export formats:

- CSV
- PDF
- XLSX, optional

---

## Feature Module 10 — Marketing and EPK System

Create a promotional asset system for every artist and release.

### Artist EPK

Each artist should have:

- Bio
- Press photos
- Logos
- Social links
- Contact info
- Booking info
- Press quotes
- Featured videos
- Featured releases
- Downloadable press kit

### Release Campaign Kit

Each release should have:

- Cover art
- Promo images
- Audio snippets
- Video teasers
- Captions
- Hashtags
- Smart links
- QR codes
- Press release
- Email copy
- Social media assets

### Campaign Workflow

Campaign stages:

1. Draft
2. Asset Collection
3. Copy Review
4. Manager Approval
5. Launch Scheduled
6. Live
7. Report Complete

---

## Feature Module 11 — Distribution Readiness

The platform should prepare releases for eventual external distribution, even if direct delivery to DSPs is not active yet.

### Required Distribution Fields

Add fields for:

- ISRC
- UPC
- Label name
- Copyright line
- Publishing line
- Territory rights
- Release date
- Original release date
- Pre-order date
- Artist role
- Contributor roles
- Explicit status
- Language
- Genre
- Subgenre
- Price tier, if relevant
- Deal terms, if relevant

### Export Packages

Generate a complete release export package containing:

- WAV masters
- Cover art
- Metadata CSV/JSON
- Credits
- ISRC/UPC info
- Lyrics
- Ownership/split report
- Release notes

### Future DDEX Support

Plan for DDEX ERN compatibility later. Do not block the current build on full DDEX delivery, but structure metadata cleanly so DDEX export can be added in a future phase.

---

## Feature Module 12 — Notifications and Activity Log

### Notifications

Notify users when:

- A release needs approval
- Metadata is missing
- A split is disputed
- A release is scheduled
- A release goes live
- A new asset is uploaded
- A contract is uploaded
- A campaign task is due
- A song receives airplay
- A song crosses a stream/sales milestone

Notification channels:

- In-app
- Email
- Optional SMS later

### Activity Log

Maintain an audit trail for:

- Asset uploads
- Asset deletes
- Metadata edits
- Release approvals
- Split edits
- Contract uploads
- Permission changes
- Publish actions
- Payment changes

Each log entry should include:

- User
- Role
- Action
- Timestamp
- Object changed
- Previous value, if applicable
- New value, if applicable

---

## Suggested Database Models

Use existing platform architecture where possible, but the system should support models similar to the following.

### users

- id
- name
- email
- password_hash/auth_provider
- role_id
- status
- created_at
- updated_at

### roles

- id
- name
- description
- permissions_json

### artists

- id
- name
- slug
- bio
- image_url
- banner_url
- social_links_json
- status
- created_at
- updated_at

### artist_team_members

- id
- artist_id
- user_id
- role
- permissions_json
- status

### songs

- id
- artist_id
- title
- slug
- isrc
- genre
- bpm
- musical_key
- explicit_status
- lyrics
- metadata_json
- status
- created_at
- updated_at

### song_assets

- id
- song_id
- asset_type
- file_url
- file_name
- mime_type
- file_size
- version
- uploaded_by
- access_level
- created_at

### releases

- id
- artist_id
- title
- release_type
- upc
- release_date
- cover_art_url
- status
- approval_status
- visibility
- monetization_type
- created_by
- created_at
- updated_at

### release_tracks

- id
- release_id
- song_id
- track_number

### credits

- id
- song_id
- contributor_name
- contributor_user_id
- role
- percentage
- notes

### splits

- id
- song_id
- party_name
- party_user_id
- split_type
- percentage
- approval_status
- dispute_status
- notes

### contracts

- id
- related_type
- related_id
- file_url
- contract_type
- uploaded_by
- status
- created_at

### streams

- id
- song_id
- user_id
- session_id
- duration_played
- completed
- skipped
- location_json
- device_json
- referral_source
- created_at

### purchases

- id
- user_id
- artist_id
- release_id
- song_id
- product_type
- amount
- currency
- payment_provider
- payment_status
- created_at

### airplay_spins

- id
- song_id
- artist_id
- station_name
- station_type
- market
- country
- played_at
- detection_source
- confidence_score
- estimated_audience
- campaign_id
- created_at

### campaigns

- id
- artist_id
- release_id
- name
- campaign_type
- start_date
- end_date
- status
- created_by
- created_at

### activity_logs

- id
- user_id
- action
- object_type
- object_id
- previous_value_json
- new_value_json
- created_at

---

## API Requirements

Create or extend API endpoints for the following areas.

### Auth and Permissions

- Login/logout
- Invite user
- Assign role
- Update permissions
- Remove team member

### Artists

- Create artist
- Update artist
- Get artist profile
- Get artist dashboard
- Assign team member

### Songs and Assets

- Upload song asset
- Update song metadata
- Get song assets
- Delete/archive asset
- Generate preview file
- Set access level

### Releases

- Create release
- Update release
- Add track to release
- Submit release for approval
- Approve/reject release
- Schedule release
- Publish release
- Archive release

### Streaming

- Get stream URL
- Log play start
- Log play progress
- Log completed play
- Log skip
- Get stream analytics

### Purchases

- Create checkout session
- Confirm purchase
- Generate download link
- Get purchase history
- Get revenue report

### Rights/Splits

- Add split
- Update split
- Approve split
- Dispute split
- Upload contract
- Lock split sheet

### Airplay

- Register fingerprint
- Import third-party airplay data
- Add manual spin report
- Get airplay dashboard
- Export airplay report

### Reports

- Export artist report
- Export release report
- Export revenue report
- Export airplay report
- Export catalog report

---

## UI Pages Needed

### Public Pages

- Home
- Discover
- Artist profile
- Release page
- Song page
- Playlist page
- Video page
- Fan library
- Purchase/download page

### Private Dashboard Pages

- Dashboard home
- Artist management
- Catalog vault
- Song detail
- Release builder
- Release approval queue
- Asset manager
- Rights and splits
- Contracts
- Analytics
- Revenue
- Airplay monitor
- Campaigns
- EPK builder
- User/team management
- Settings

---

## Security Requirements

Because the platform will manage masters, contracts, ownership data, and potentially revenue, security must be treated as a major feature.

Implement:

- Role-based access control
- Secure file storage
- Signed/private asset URLs
- Expiring download links
- Audit logs
- Two-factor authentication, recommended
- Password reset
- Account status controls
- Upload validation
- File type restrictions
- Virus/malware scanning if available
- Backup strategy
- Encrypted sensitive fields where needed

---

## Monetization Options

The platform should support multiple monetization models.

### Platform Revenue Models

- Artist subscription plans
- Label/executive account plans
- Commission on music sales
- Commission on downloads
- Premium analytics add-on
- Airplay monitoring add-on
- Catalog vault/storage plan
- Campaign management add-on
- White-label version for labels/managers

### Artist Revenue Models

- Streaming revenue pool, internal model
- Direct song sales
- Album sales
- Fan subscriptions
- Exclusive drops
- Stem/licensing sales
- Music video sales
- Merch/event linkouts

---

## Implementation Phases

### Phase 1 — Foundation

Priority:

- Confirm current platform stack
- Audit existing database
- Audit current user system
- Audit current music upload/player system
- Add role-based permissions
- Add artist/team structure
- Add catalog vault
- Add song metadata model
- Add secure asset upload

Deliverable:

A working private catalog system with controlled access.

### Phase 2 — Release Builder

Priority:

- Add single/EP/album release workflow
- Add cover art and metadata validation
- Add tracklist builder
- Add approval statuses
- Add scheduling and publishing logic
- Add release pages

Deliverable:

Artists/managers can create, approve, schedule, and publish releases.

### Phase 3 — Streaming and Listener Experience

Priority:

- Improve public player
- Track streams
- Add playlists/favorites
- Add artist pages
- Add release pages
- Add analytics events

Deliverable:

A listener experience similar to independent Spotify-style streaming.

### Phase 4 — Sales and Downloads

Priority:

- Add paid products
- Add checkout/payment gateway
- Add purchase history
- Add download permissions
- Add revenue reporting

Deliverable:

Platform supports iTunes-style digital sales and protected downloads.

### Phase 5 — Rights, Splits, and Contracts

Priority:

- Add split sheets
- Add contributor approvals
- Add contract uploads
- Add dispute status
- Add locked split data
- Add ownership reports

Deliverable:

Platform can manage ownership and rights information for each song/release.

### Phase 6 — Executive Dashboard and Reporting

Priority:

- Add executive-level dashboard
- Add artist/release performance reports
- Add catalog reports
- Add revenue reports
- Add export tools

Deliverable:

Executives can monitor the entire catalog and business performance.

### Phase 7 — Broadcast / Airplay Intelligence

Priority:

- Add manual airplay tracking first
- Add third-party data import option
- Add fingerprinting architecture plan
- Add airplay dashboard
- Add campaign-based airplay reports

Deliverable:

Platform can track radio/broadcast activity and show airplay reports.

### Phase 8 — Distribution Readiness

Priority:

- Add distributor-ready export packages
- Add ISRC/UPC completeness checks
- Add metadata export CSV/JSON
- Prepare structure for future DDEX ERN export

Deliverable:

Platform can package releases for external distribution and future direct DSP delivery.

---

## Build Priorities for Manus.ai

Start with the features that make the platform operational and valuable immediately.

### Must-Have First

1. Role-based dashboards
2. Catalog vault
3. Song metadata
4. Secure asset upload
5. Release builder
6. Approval workflow
7. Public streaming pages
8. Stream tracking
9. Artist/manager/executive dashboard views

### Should-Have Next

1. Sales/downloads
2. Rights and splits
3. Contracts
4. Campaign assets
5. EPK builder
6. Revenue reports
7. Airplay manual/import dashboard

### Future Advanced Features

1. Audio fingerprinting
2. DDEX export
3. Direct DSP delivery
4. AI campaign generation
5. Sync licensing marketplace
6. White-label label portals
7. Mobile app

---

## Important Product Positioning

Do not position this as simply another Spotify clone.

Position it as:

> An independent music control center where artists, managers, and executives manage the full life cycle of a record — from upload, ownership, release, streaming, promotion, airplay, analytics, and monetization — without losing control of the assets.

---

## Final Notes for Manus.ai

Please inspect the existing platform before rebuilding anything. The goal is to extend the current platform, not replace it.

Before implementation, identify:

- Current framework/CMS
- Current database structure
- Current user/auth system
- Current upload/storage system
- Current music player system
- Current admin dashboard
- Current payment system, if any
- Current hosting environment
- Current API/backend structure

Then map each feature above into the existing architecture using the least disruptive path.

The highest priority is to make the platform useful for real music teams: artists, managers, executives, producers, engineers, and publicists.

