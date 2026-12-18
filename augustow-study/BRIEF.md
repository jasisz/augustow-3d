# Research Rynek Zygmunta Augusta, Augustów, Poland

Start with one walkable area. Record its local name, aliases, a bounding box in west, south, east, north order and a target date. List the landmarks, ordinary blocks and crossings that should be recognisable.

## Search plan

Search in Polish and English. Translate the keywords and also try district names, street names and local abbreviations. Open the issuing organisation's dataset and terms pages. Search results alone are leads.

| Topic | First stop | Starting query |
| --- | --- | --- |
| map | Municipal GIS and OpenStreetMap | Rynek Zygmunta Augusta, Augustów, Poland open data building footprints streets district boundary |
| terrain | National mapping agency | Rynek Zygmunta Augusta, Augustów, Poland bare earth DTM lidar elevation vertical datum |
| water | Water authority, local catchment register, navigation office and ferry operator | Rynek Zygmunta Augusta, Augustów, Poland river shoreline stream culvert lake pond reservoir canal flow direction pier seasonal ferry GTFS |
| buildings | Planning office and heritage register | Rynek Zygmunta Augusta, Augustów, Poland building heights floors roof plan architecture |
| mobility | Road authority and transit operator | Rynek Zygmunta Augusta, Augustów, Poland cycleways bridges traffic counts GTFS timetable |
| landscape | Parks department and public works | Rynek Zygmunta Augusta, Augustów, Poland tree inventory land cover parks fountains |
| lighting | Lighting operator and city engineering office | Rynek Zygmunta Augusta, Augustów, Poland street lights bridge supports facade lighting |
| places | Education registers and operator directories | Rynek Zygmunta Augusta, Augustów, Poland schools universities fuel stations shops public art |
| imagery | National orthophoto service and local archives | Rynek Zygmunta Augusta, Augustów, Poland orthophoto aerial imagery year reuse terms |
| lidar | National or municipal survey office | Rynek Zygmunta Augusta, Augustów, Poland LAS LAZ classified point cloud flight date vertical datum |
| heritage | Heritage office, architects and local societies | Rynek Zygmunta Augusta, Augustów, Poland protected sites architecture guide churches civic landmarks |
| structures | Road authority and bridge operator | Rynek Zygmunta Augusta, Augustów, Poland bridge decks tunnels grade separation lighting |
| public_art | City art commission and utilities | Rynek Zygmunta Augusta, Augustów, Poland public art monuments ornamental fountains opening season |
| transit_fleet | Transit operator and procurement archives | Rynek Zygmunta Augusta, Augustów, Poland vehicle roster fleet deliveries bus tram livery roof dimensions |
| road_fleet | Vehicle register, fleets and traffic surveys | Rynek Zygmunta Augusta, Augustów, Poland common cars vans taxi liveries fleet registrations hourly traffic |
| stories | Libraries, archives, museums and street naming commission | Rynek Zygmunta Augusta, Augustów, Poland street history neighbourhood stories archive images origins of stop names |

## Handoff

Read PROGRESS.md before resuming. Use ./city track STUDY to check the latest state. Log the work, evidence and next step after each meaningful pass. Keep unresolved tasks in the backlog. See docs/TRACKING.md.

1. Edit sources.json. Duplicate a row for each additional source. Record what you checked, even if a layer is unavailable. Use the field definitions in docs/RESEARCH.md.
2. Keep raw downloads outside Git. Separate permitted build inputs from visual references. Treat unclear terms as unresolved. Keep the original URL, dates, CRS, units, gaps and changes.
3. Prepare the first area profile following docs/BUILD.md. Run the research review with --area and inspect the missing tags and unresolved sources.
4. Run ./city survey. Rank significant buildings, check ordinary roofs and review fountains, schools, fuel stations, artwork and lighting. Use ./city lidar for a classified point cloud when available.
5. Check waterways separately using docs/WATER.md. Confirm open surfaces, flow, shorelines, buried reaches and seasonal services. Test expected water with ./city water and log gaps.
6. Link fleet and timetable evidence separately. Attach sourced place stories. Use docs/FIELDWORK.md and docs/MUNICIPAL.md for the full sequence and fallbacks.
7. Build and verify the district. Open ./city play, compare two camera angles and record conflicts, estimates, unsupported layers and the next checks.
