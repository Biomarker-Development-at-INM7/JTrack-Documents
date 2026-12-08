=========================================================================================================
Garmin Integration
=========================================================================================================

JTrack Social supports compatible Garmin wearables through the **Garmin Health Standard SDK** on Android and iOS. The phone communicates directly with the watch over Bluetooth; the Garmin Connect app and a participant-owned Garmin account are not required for the JTrack study workflow.

The study configuration determines which wearable signals are requested and at which supported sampling interval. Availability still depends on the watch model, firmware, SDK support, and the Garmin features licensed for the JTrack deployment.

.. note::

   **Publishing research using Garmin data?** Identify the device model and
   Garmin Health Standard SDK, and check the applicable attribution requirements.
   See :ref:`Acknowledging Garmin in Publications <garmin-publications>` for
   suggested wording. **Contact** :ref:`our team <contact-us>` **for more details**
   about the requirements for your JTrack study.

The Garmin integration currently supports:

- pairing and study-specific watch configuration;
- automatic background synchronization where the operating system permits it;
- foreground synchronization whenever JTrack Social becomes active;
- manual watch-to-phone synchronization and server upload;
- local FIT-file processing and downsampling; and
- device status, firmware, configuration, and diagnostic tools for administrators.

Wearable Sensors include:

- Actigraphy
- BBI
- Calories
- Enhanced BBI
- Heart Rate
- PPG (only on supported and licensed devices)
- Respiration
- Skin Temperature
- SpO2
- Steps
- Stress
- Wrist Status
- Zero Crossing

.. note::

   Garmin wearable functionality is shown only when Garmin sensors are enabled by the study administrator. A signal listed here is not a guarantee that every Garmin model exposes it.

.. _recommended-garmin-devices:

Recommended Garmin Devices
+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

The **vívoactive 6** is the primary JTrack recommendation because it is the model currently used and tested by the project. It provides a useful balance of health signals, battery life, size, availability, and cost.

The table below compares built-in consumer-device capabilities that are relevant when selecting study hardware. ``✓`` means that Garmin documents the feature for the device; ``✗`` means that the device does not provide it. These entries do **not** guarantee that the measurement is exposed by the Garmin Health Standard SDK or by the current JTrack license.

.. list-table:: Garmin devices for study planning
   :header-rows: 1
   :stub-columns: 1
   :widths: 24 15 15 15 15 15

   * - Capability
     - Forerunner 55
     - vívoactive 6
     - Forerunner 570
     - fēnix 8 Pro
     - CIRQA Smart Band
   * - JTrack recommendation
     - Budget candidate
     - **Recommended and tested**
     - Current running watch
     - Flagship / specialist studies
     - Promising; validate first
   * - Approximate market position
     - Entry level; often discounted near €100
     - Mid-range health and fitness
     - Advanced running and triathlon
     - Premium multisport flagship
     - Screenless health band
   * - Wrist heart rate
     - ✓
     - ✓
     - ✓
     - ✓
     - ✓
   * - Pulse Ox / SpO2
     - ✗
     - ✓
     - ✓
     - ✓
     - ✓
   * - Respiration, stress, and steps
     - ✓
     - ✓
     - ✓
     - ✓
     - ✓
   * - Sleep tracking
     - ✓
     - ✓
     - ✓
     - ✓
     - ✓
   * - Skin-temperature feature
     - ✗
     - ✗
     - ✓
     - ✓
     - ✓
   * - Accelerometer
     - ✓
     - ✓
     - ✓
     - ✓
     - ✓
   * - Gyroscope
     - ✗
     - ✓
     - ✓
     - ✓
     - ✗
   * - On-device GPS
     - ✓
     - ✓
     - ✓
     - ✓
     - ✗
   * - Barometric altimeter
     - ✗
     - ✗
     - ✓
     - ✓
     - ✗
   * - Published smartwatch-mode battery life
     - Up to 14 days
     - Up to 11 days
     - Up to 10–11 days, depending on size
     - Up to 27 days for the 51 mm AMOLED model
     - Up to 10 days

Selection Guidance
-------------------------------------------

**For most JTrack studies**
   Use the **vívoactive 6**. It is the project's reference device and has already produced Heart Rate, BBI, Enhanced BBI, respiration, SpO2, stress, steps, actigraphy, and related FIT data in the JTrack workflow.

**For a low-cost pilot**
   The **Forerunner 55** may be available near €100 through discounts or remaining stock, but it lacks Pulse Ox, skin temperature, and a gyroscope. Confirm exact Garmin Health Standard SDK support with Garmin before purchasing a study batch.

**For running-focused studies**
   The **Forerunner 570** adds newer health sensing, skin-temperature features, multi-band positioning, and advanced training functionality. It should still be validated with the study's exact JTrack signal list.

**For outdoor or specialist protocols**
   The **fēnix 8 Pro** offers the broadest hardware set, long battery life, premium positioning, and rugged construction. It is usually unnecessary for standard passive health monitoring and substantially increases device cost.

**For discreet 24/7 wear**
   The new **CIRQA Smart Band** is screenless and provides heart rate, Pulse Ox, respiration, stress, sleep, skin temperature, steps, and up to 10 days of battery life. It relies on connected phone GPS and is not yet a JTrack reference device. Confirm Standard SDK compatibility and complete an end-to-end pilot before choosing it for a study.

.. important::

   Garmin's `Health SDK overview <https://developer.garmin.com/health-sdk/overview/>`_ lists supported device families and signal categories but warns that some individual models may not be supported. Before procurement, ask Garmin Health to confirm the exact model and required Standard SDK features, then test pairing, configuration, FIT transfer, ingestion, and upload in JTrack Social.

Consumer feature references: `Forerunner 55 and vívoactive 6 comparison <https://www.garmin.com/en-US/compare/?compareProduct=1555457&compareProduct=741137>`_, `Forerunner 570 announcement <https://www.garmin.com/en-US/newsroom/press-release/sports-fitness/garmin-unveils-the-forerunner-570-and-forerunner-970-its-newest-gps-running-and-triathlon-smartwatches-for-performance-driven-athletes/>`_, `fēnix 8 Pro comparison <https://www.garmin.com/en-US/compare/?compareProduct=1703902>`_, and `CIRQA product page <https://www.garmin.com/en-US/p/1989182/>`_. Features and prices can change by region, firmware, and date.

.. _garmin-architecture:

Collection and Processing Architecture
+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

Garmin records data on the watch and transfers archived FIT files to JTrack Social. JTrack then processes those files into the common JTrack ``HealthSensor`` format before upload.

On iOS, the Garmin SDK is configured to persist FIT files while JTrack performs the data processing itself. Two input paths are handled:

* **Custom Logging FIT:** high-resolution signals such as heart rate, BBI, Enhanced BBI, respiration, SpO2, stress, steps, actigraphy, wrist status, and other configured custom-logging fields.
* **Wellness FIT:** Garmin wellness records that are mapped through the corresponding Garmin wellness sensor definitions.

Samples are downsampled **before** Core Data objects are created. They are grouped into timestamp buckets and inserted in batches, which avoids creating millions of temporary database objects for high-frequency recordings.

Supported configured intervals currently include ``1 s``, ``10 s``, ``30 s``, ``1 min``, ``5 min``, ``10 min``, and ``15 min``. The chosen interval is applied per configured wearable signal. High-resolution values present in a FIT file, such as BBI or Enhanced BBI, are retained according to their signal-specific processing rather than being interpreted as a continuous 64 Hz waveform.

Passive and Active Measurements
-------------------------------------------

Normal Garmin monitoring uses the signals and intervals configured in JDash. Active Labeling can additionally associate wearable data with a defined task window, but it does not automatically unlock raw signals that the Garmin SDK, watch model, or license does not expose.

Raw PPG and other experimental high-frequency cardio streams are therefore device- and license-dependent. Administrators can use the experimental Garmin diagnostic view to test the maximum available mode, including the explicit case where PPG is not licensed. These tests are diagnostic tools and are not part of the standard passive-monitoring protocol.

|

Getting Started (JDash Study Setup)
+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

To enable Garmin support in a study, Garmin wearable sensors must first be configured in the :ref:`JDash wearable configuration <wearables>`.
Open `JDash <https://jdash.inm7.de/>`_ to create or edit the study.
Participants should complete :doc:`JTrack Social enrollment <Social>` before
following the :ref:`pairing instructions <garmin-pair>`.

Example configuration:

.. image:: _static/JDash_Garmin.png
   :width: 90%
   :align: center

The wearable configuration is downloaded after enrollment and stored on the phone. Each configured entry can specify the wearable, signal name, sampling rate, and unit. JTrack Social exposes the effective wearable configuration in its information and administration views.

|

Configure on the Phone (JTrack Social)
+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

.. _garmin-pair:

Pairing after Enrollment
-------------------------------------------

After successful enrollment into a Garmin-enabled study, participants can pair their Garmin smartwatch directly inside the JTrack Social app by either responding to the popup or going to the Garmin Dashboard and clicking ``Pair``.
The popup will guide the user through the process.

On iOS, open **Garmin** from the main menu and choose **Pair device** or **+**.
Keep the watch nearby, enable Bluetooth, and pair through JTrack rather than the
iPhone Bluetooth settings or Garmin Connect. Follow the watch's pairing menus:
**Settings → Connectivity → Phone → Pair Phone** on newer firmware, or
**Settings → Connectivity → Pair Phone** on older firmware. Keep the watch awake
and **do not scan the QR code displayed on the watch**. The guide can show older
menu screenshots when needed. In the device search, wait for the intended watch
to appear; an empty search screen is not a successful pairing.

.. raw:: html

   <div style="display:flex; gap:30px; justify-content:center; flex-wrap:wrap; margin-top:20px; margin-bottom:20px;">

      <div style="text-align:center;">
         <img src="_static/GarminPair1.png" style="width:280px; border-radius:12px;">
         <div style="margin-top:8px;"><strong>Step 1</strong></div>
      </div>

      <div style="text-align:center;">
         <img src="_static/GarminPair2.png" style="width:280px; border-radius:12px;">
         <div style="margin-top:8px;"><strong>Step 2</strong></div>
      </div>
    </div>

.. raw:: html

   <div style="display:flex; gap:30px; justify-content:center; align-items:flex-start; flex-wrap:wrap; margin-top:20px; margin-bottom:20px;">
      <!-- Step 3 main image -->
      <div style="text-align:center;">
         <img src="_static/GarminPair3.png"
              style="width:280px; border-radius:12px;">
         <div style="margin-top:8px;">
            <strong>Step 3</strong>
         </div>
      </div>

      <!-- Slider sequence -->
      <div style="display:flex; flex-direction:column; gap:12px;">
         <img src="_static/GarminPair4.png"
              style="width:180px; border-radius:12px;">
         <img src="_static/GarminPair5.png"
              style="width:180px; border-radius:12px;">
         <img src="_static/GarminPair6.png"
              style="width:180px; border-radius:12px;">
      </div>
   </div>

.. raw:: html

   <div style="display:flex; gap:30px; justify-content:center; flex-wrap:wrap; margin-top:20px; margin-bottom:20px;">

      <div style="text-align:center;">
         <img src="_static/GarminPairingSelect.png" style="width:280px; border-radius:12px;">
         <div style="margin-top:8px;"><strong>Step 4</strong></div>
      </div>

      <div style="text-align:center;">
         <img src="_static/GarminPairingProcess.png" style="width:280px; border-radius:12px;">
         <div style="margin-top:8px;"><strong>Pairing process</strong></div>
      </div>
    </div>


.. only:: language_de

   .. image:: image/DE/Social/iOS/garmin/SocialGarminEmpty.png
      :width: 300px
      :align: center
      :alt: Garmin screen with no paired devices and the Pair device control

On Android, open **Garmin** from the main menu, scan for nearby watches, select the intended device, and choose **Connect selected watch**. Confirm that the pairing codes match. If Android requests a companion-device association, confirm the intended watch and then check its status. Companion registration is separate from sensor settings and does not guarantee uninterrupted background collection.

.. only:: language_de

   .. raw:: html

      <div style="display:flex;flex-wrap:wrap;gap:20px;justify-content:center;align-items:flex-start;margin:20px 0">
         <img src="_static/DE/Social/Android/garmin/SocialAndroidGarminEmptyDE.jpg" alt="SocialAndroidGarminEmptyDE" style="width:280px;max-width:100%;height:auto;border-radius:12px">
         <img src="_static/DE/Social/Android/garmin/SocialAndroidGarminSelectDE.jpg" alt="SocialAndroidGarminSelectDE" style="width:280px;max-width:100%;height:auto;border-radius:12px">
         <img src="_static/DE/Social/Android/garmin/SocialAndroidGarminPairDE.jpg" alt="SocialAndroidGarminPairDE" style="width:280px;max-width:100%;height:auto;border-radius:12px">
         <img src="_static/DE/Social/Android/garmin/SocialAndroidGarminPairCompanionDE.jpg" alt="SocialAndroidGarminPairCompanionDE" style="width:280px;max-width:100%;height:auto;border-radius:12px">
         <img src="_static/DE/Social/Android/garmin/SocialAndroidGarminCompanionDE.jpg" alt="SocialAndroidGarminCompanionDE" style="width:280px;max-width:100%;height:auto;border-radius:12px">
         <img src="_static/DE/Social/Android/garmin/SocialAndroidGarminPairedDE.jpg" alt="SocialAndroidGarminPairedDE" style="width:280px;max-width:100%;height:auto;border-radius:12px">
      </div>


After pairing, JTrack Social configures the Garmin device according to the study settings defined in JDash.

This includes:

- Enabled sensors
- Sampling intervals
- Supported collection settings

The configuration process may take several seconds.

In the device list, select the **+** beside the study watch and wait while
**Connecting** is shown. If it is not listed, use **Start scan** and the
on-screen pairing-mode help before trying again.

|

Configure the Watch
-------------------------------------------

When starting a Garmin watch for the first time information about the user is being asked by the watch (age, gender, weight, height, etc.).
This is required by Garmin for internal Watch algorithms to function properly.
Occasionally, e.g. if a watch has not been set-up by a participant, an additional configuration of user settings on the watch is needed.
Therefore a configuration dialogue appears that asks for relevant information after a successful pairing. These get passed straight to the watch.

.. raw:: html

   <div style="display:flex; gap:30px; justify-content:center; flex-wrap:wrap; margin-top:20px; margin-bottom:20px;">

      <div style="text-align:center;">
         <img src="_static/GarminDashboardConfigAfterPairing.png" style="width:280px; border-radius:12px;">
         <div style="margin-top:8px;"><strong>iOS</strong></div>
      </div>

      <div style="text-align:center;">
         <img src="_static/AndroidGarminConfig.png" style="width:280px; border-radius:12px;">
         <div style="margin-top:8px;"><strong>Android</strong></div>
      </div>

   </div>

.. note::

   Enter the requested birth year, height, weight, and biological sex, and review
   the date format, time format, and units. On iOS, use **Save to device** to apply
   the profile. The example values in the screenshot are not recommended settings.

On Android, the profile uses **age** rather than a birth date. Review height, weight, sex, dominant hand, date and time formats, and units, then choose **Save to Garmin watch** and wait for synchronization.

.. only:: language_de

   .. raw:: html

      <div style="display:flex;flex-wrap:wrap;gap:20px;justify-content:center;align-items:flex-start;margin:20px 0">
         <img src="_static/DE/Social/Android/garmin/SocialAndroidGarminCOnfig2DE.jpg" alt="SocialAndroidGarminCOnfig2DE" style="width:280px;max-width:100%;height:auto;border-radius:12px">
         <img src="_static/DE/Social/Android/garmin/SocialAndroidGarminConfigApplyDE.jpg" alt="SocialAndroidGarminConfigApplyDE" style="width:280px;max-width:100%;height:auto;border-radius:12px">
      </div>

These profile values are passed to the watch so Garmin's internal algorithms can operate correctly. JTrack does not use them as research measurements or upload them as participant sensor records.

|

Garmin Dashboard
-------------------------------------------

The Garmin Dashboard is accessible from the main menu:

.. raw:: html

   <div style="display:flex; gap:30px; justify-content:center; flex-wrap:wrap; margin-top:20px; margin-bottom:20px;">

      <div style="text-align:center;">
         <img src="_static/GarminStart.png" style="width:280px; border-radius:12px;">
         <div style="margin-top:8px;"><strong>iOS</strong></div>
      </div>

      <div style="text-align:center;">
         <img src="_static/AndroidGarminStart.png" style="width:280px; border-radius:12px;">
         <div style="margin-top:8px;"><strong>Android</strong></div>
      </div>

   </div>

It provides an overview of:

- Paired devices
- Battery level
- Connection state
- Last synchronization
- Local wearable data status
- Synchronization and upload progress

Compare the **Synchronized** and **Sent** timestamps: retrieving data from the
watch and uploading it to the server are separate steps. **New data available**
can appear even after a synchronization has completed.

**No new data** describes the current pending-data state; it does not mean
that the watch has never collected data. Use **Device configuration** to
review the watch profile. **Sync all devices** retrieves wearable recordings;
**Send all data** uploads locally stored wearable data. These are separate
steps from the Bluetooth connection state.

The dashboard also provides manual synchronization and device management functionality.

.. raw:: html

   <div style="display:flex; gap:30px; justify-content:center; flex-wrap:wrap; margin-top:20px; margin-bottom:20px;">

      <div style="text-align:center;">
         <img src="_static/GarminDashboardConnected.png" style="width:280px; border-radius:12px;">
         <div style="margin-top:8px;"><strong>iOS</strong></div>
      </div>

      <div style="text-align:center;">
         <img src="_static/AndroidGarminOverview.png" style="width:280px; border-radius:12px;">
         <div style="margin-top:8px;"><strong>Android</strong></div>
      </div>

   </div>

|

On Android, the main-screen Garmin card distinguishes an ongoing watch synchronization from a completed connection state. Check the last synchronization time separately from the server upload.

.. only:: language_de

   .. raw:: html

      <div style="display:flex;flex-wrap:wrap;gap:20px;justify-content:center;align-items:flex-start;margin:20px 0">
         <img src="_static/DE/Social/Android/garmin/SocialAndroidMainGarminSyncDE.jpg" alt="SocialAndroidMainGarminSyncDE" style="width:280px;max-width:100%;height:auto;border-radius:12px">
         <img src="_static/DE/Social/Android/garmin/SocialAndroidMainGarminDoneDE.jpg" alt="SocialAndroidMainGarminDoneDE" style="width:280px;max-width:100%;height:auto;border-radius:12px">
      </div>

Pair / Unpair Devices
-------------------------------------------

Participants can pair or unpair Garmin devices directly inside the Garmin Dashboard.
Pairing works in the same way as explained in :ref:`garmin-pair`.

Unpairing disables future JTrack collection from that watch and removes the app-side device association and watch-side study configuration.

Before unpairing, use the available synchronization controls to retrieve and upload pending records. Unpairing removes:

- Device association
- Active synchronization
- Watch-side study configuration

.. warning::

   Unpairing a device stops future wearable data collection for the study.

.. raw:: html

   <div style="display:flex; gap:30px; justify-content:center; flex-wrap:wrap; margin-top:20px; margin-bottom:20px;">

      <div style="text-align:center;">
         <img src="_static/GarminUnpair.png" style="width:280px; border-radius:12px;">
         <div style="margin-top:8px;"><strong>Unpair</strong></div>
      </div>

      <div style="text-align:center;">
         <img src="_static/GarminDashboardUnconnected.png" style="width:280px; border-radius:12px;">
         <div style="margin-top:8px;"><strong>Status after unpair</strong></div>
      </div>

   </div>

.. note::
   The app cannot override iOS Bluetooth settings. To remove the system-level Bluetooth association, open ``Settings -> Bluetooth`` on the iPhone and remove the Garmin watch manually.

|

On Android, **Remove watch** removes the watch from JTrack, disables Garmin logging, and removes this app's companion association. The watch may remain paired in Android or Garmin system settings.

.. only:: language_de

   .. raw:: html

      <div style="display:flex;flex-wrap:wrap;gap:20px;justify-content:center;align-items:flex-start;margin:20px 0">
         <img src="_static/DE/Social/Android/garmin/SocialAndroidGarminUnpairDE.jpg" alt="SocialAndroidGarminUnpairDE" style="width:280px;max-width:100%;height:auto;border-radius:12px">
      </div>

Sync to Phone
-------------------------------------------

Wearable data is first synchronized locally from the Garmin watch to the participant phone and then ingested from FIT into Core Data.

Synchronization can occur:

- Automatically in the background
- Whenever the app becomes active
- Manually using ``Sync to Phone``

The synchronization process downloads new recordings, processes both custom-logging and wellness FIT files, downsamples configured signals, and inserts the resulting records in batches. iOS may limit background execution time; JTrack therefore also retries this work in the foreground.


On iOS, the synchronization popup shows percentage progress and explains that
firmware transfers or larger Garmin recordings may take a few minutes. Keep
the watch nearby and let the operation finish before checking the timestamps.

.. only:: language_de

   .. image:: image/DE/Social/iOS/overview/SocialMainSyncDE.PNG
      :width: 350px
      :align: center
      :alt: Synchronization popup showing progress and an explanation of firmware or larger Garmin transfers

.. only:: language_en

   .. image:: _static/GarminSave.png
      :width: 350
      :align: center

|

Send to Server
-------------------------------------------

After synchronization and local FIT ingestion, Garmin records are sent sequentially by sensor to the study server.

Uploads occur automatically when all of these conditions are met:

- Wi-Fi is connected
- Internet access is available
- The server is reachable
- Background processing is permitted

Wearable transfer is Wi-Fi-only. Participants and administrators may also trigger synchronization and upload from the Garmin Dashboard. General manual phone-data synchronization does not duplicate Garmin transfer because the wearable dashboard owns this workflow.

.. important::

   When the study duration has ended, JTrack stops starting new Garmin collection and does not fetch additional wearable data during the 48-hour final SensorKit waiting period. The final verified study-leave workflow handles data that was already stored locally.

.. only:: language_en

   .. image:: _static/GarminSend.png
      :width: 350
      :align: center

|

Firmware Update
-------------------------------------------

The Garmin Dashboard can detect and perform firmware updates made available through Garmin device services.

Participants may be prompted to update the watch firmware. Study staff should schedule updates so they do not interrupt an active measurement or synchronization.

The iOS **Garmin Update available** prompt offers **Perform now** or
**Remind me later** and asks you to keep the watch nearby with more than
**50% battery**. Charge it first if necessary. The transfer screen shows the
watch, version information, percentage progress, and estimated remaining time.
Treat the displayed versions as an example; confirm the device's reported
firmware after completion rather than inferring success from a progress bar.

.. only:: language_de

   .. image:: image/DE/Social/iOS/garmin/SocialGarminFirmPopupDE.PNG
      :width: 350px
      :align: center
      :alt: Garmin firmware update prompt with battery guidance, Perform now, and Remind me later


.. note::

   Firmware updates are handled through Garmin device services and may require several minutes.

.. image:: _static/GarminFirmwareUpdate.png
   :width: 350
   :align: center

.. only:: language_de

   .. image:: image/DE/Social/iOS/garmin/SocialGarminPairedFirmwareDE.PNG
      :width: 300px
      :align: center
      :alt: Paired Garmin dashboard displaying firmware version, battery level, and synchronization and sent timestamps


On Android, the firmware prompt lists available updates. **Queue update** schedules the download; the next Garmin synchronization needs internet access to complete correctly.

.. only:: language_de

   .. raw:: html

      <div style="display:flex;flex-wrap:wrap;gap:20px;justify-content:center;align-items:flex-start;margin:20px 0">
         <img src="_static/DE/Social/Android/garmin/SocialAndroidGarminFirmwareDE.jpg" alt="SocialAndroidGarminFirmwareDE" style="width:280px;max-width:100%;height:auto;border-radius:12px">
      </div>


|

.. _garmin-admin-tools:

Features for Study Administrators
+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

On iOS, open **Administration → Garmin Debug** for the protected diagnostics.
Some **Advanced** and **Console** controls remain in English even when the app
language is German; use their displayed labels. These tools are for study staff,
not routine participant actions.

Overwrite Watch Configuration
-------------------------------------------

Administrators can overwrite the active Garmin watch configuration directly from the app via the ``Config`` tab in the Garmin administration dashboard.
The device card also offers **Device configuration**.

This allows updated user settings (age, gender, weight, height, etc.) for improved accuracy of Garmin measurements.

.. raw:: html

   <div style="display:flex; gap:30px; justify-content:center; flex-wrap:wrap; margin-top:20px; margin-bottom:20px;">

      <div style="text-align:center;">
         <img src="_static/GarminDashboardConfig.png" style="width:280px; border-radius:12px;">
         <div style="margin-top:8px;"><strong>iOS</strong></div>
      </div>

      <div style="text-align:center;">
         <img src="_static/AndroidGarminConfig.png" style="width:280px; border-radius:12px;">
         <div style="margin-top:8px;"><strong>Android</strong></div>
      </div>

   </div>

.. note::

    It may take some time for these changes to be properly applied to the Garmin watch.


|

.. _garmin-status-messages:

Status Messages and Counters
-------------------------------------------

Open **Messages** on the Garmin dashboard to inspect connection errors and the
last completed synchronization and data send. Read each timestamp separately:
a connection error can coexist with a successful earlier transfer. Sensor
counters accumulate **since counting began**; they do not represent the current
number of records stored on the phone or the number still awaiting upload.

.. only:: language_de

   .. image:: image/DE/Social/iOS/garmin/SocialAdminGarminDebugMeldungen.jpg
      :width: 300px
      :align: center
      :alt: Garmin messages showing connection error, completed transfers, timestamps, and cumulative sensor counters

.. _garmin-sleep-history:

Stored Sleep History
-------------------------------------------

The **Sleep** tab shows locally stored sleep history, including data already
sent, limited to enrollment through study end. **Refresh sleep data** reads the
local database; it does not fetch new data from the watch. Switch between week,
day, and eight-hour views and tap a night for details. Nights are assigned to
their start date. Missing data remain blank and incomplete sleep phases grey;
neither should be treated as proof that no sleep occurred.

.. only:: language_de

   .. image:: image/DE/Social/iOS/garmin/SocialAdminGarminDebugSleep.jpg
      :width: 300px
      :align: center
      :alt: Garmin sleep history with week/day/eight-hour views, nightly details, and sleep stages

Android provides **Garmin Settings** for sensor switches and sampling frequencies, **Garmin Live** for current values, and **Garmin Sleep Debug** for inspecting already synchronized sleep files from the last eight days. Sleep-debug results are not saved in JTrack or uploaded. Sensor names and some diagnostic controls remain in English in the German app.

.. only:: language_de

   .. raw:: html

      <div style="display:flex;flex-wrap:wrap;gap:20px;justify-content:center;align-items:flex-start;margin:20px 0">
         <img src="_static/DE/Social/Android/garmin/SocialAndroidAdminGarminSettings1.jpg" alt="SocialAndroidAdminGarminSettings1" style="width:280px;max-width:100%;height:auto;border-radius:12px">
         <img src="_static/DE/Social/Android/garmin/SocialAndroidAdminGarminSettings2.jpg" alt="SocialAndroidAdminGarminSettings2" style="width:280px;max-width:100%;height:auto;border-radius:12px">
         <img src="_static/DE/Social/Android/garmin/SocialAndroidAdminGarminSettings3.jpg" alt="SocialAndroidAdminGarminSettings3" style="width:280px;max-width:100%;height:auto;border-radius:12px">
         <img src="_static/DE/Social/Android/garmin/SocialAndroidAdminGarminLiveDE.jpg" alt="SocialAndroidAdminGarminLiveDE" style="width:280px;max-width:100%;height:auto;border-radius:12px">
         <img src="_static/DE/Social/Android/garmin/SocialAndroidAdminGarminSleepDE.jpg" alt="SocialAndroidAdminGarminSleepDE" style="width:280px;max-width:100%;height:auto;border-radius:12px">
      </div>

Advanced SDK Status
-------------------------------------------

The Garmin Dashboard includes advanced SDK status information for debugging and monitoring via the ``Advanced`` tab. These controls are available independently of the normal participant workflow.

Available information includes:

- SDK initialization state
- Bluetooth connection state
- Device readiness
- FIT ingestion and local-data state
- Effective study configuration

.. raw:: html

   <div style="display:flex; gap:30px; justify-content:center; flex-wrap:wrap; margin-top:20px; margin-bottom:20px;">

      <div style="text-align:center;">
         <img src="_static/GarminDashboardAdvanced.png" style="width:280px; border-radius:12px;">
         <div style="margin-top:8px;"><strong>iOS</strong></div>
      </div>

      <div style="text-align:center;">
         <img src="_static/AndroidGarminAdvanced.png" style="width:280px; border-radius:12px;">
         <div style="margin-top:8px;"><strong>Android</strong></div>
      </div>

   </div>

|

Console Logging for Debugging
-------------------------------------------

Garmin SDK and JTrack processing messages can be inspected through the ``Console`` tab. Logging covers the watch-to-phone, FIT-processing, and upload stages so administrators can distinguish connection problems from ingestion or server-transfer problems.

The console separates **Trigger Sync (download new FIT)**, FIT inspection and
summary, **Store last FIT → CoreData**, and **Send Garmin Data (All Sensors)**.
Downloading a FIT file does not establish that it was processed or uploaded.
Use **Copy Console** to share diagnostic text when requested by the study team.

Logs may include:

- Pairing events
- Synchronization progress
- Device communication
- Sensor configuration
- Snippets of logged data
- FIT-file processing and downsampling
- Upload operations

.. warning::

   Beware that the possible actions here are only for debugging purposes and can temporarily interfere with the participant workflow.

For phone-sensor debugging and the other protected iOS tools, see :ref:`Administrator Tools <social-admin-tools>`. For general connection and reporting checks, see :doc:`Troubleshooting <Troubleshooting>`.

.. raw:: html

   <div style="display:flex; gap:30px; justify-content:center; flex-wrap:wrap; margin-top:20px; margin-bottom:20px;">

      <div style="text-align:center;">
         <img src="_static/GarminDashboardConsole1.png" style="width:280px; border-radius:12px;">
         <div style="margin-top:8px;"><strong>iOS</strong></div>
      </div>

      <div style="text-align:center;">
         <img src="_static/AndroidGarminConsole.png" style="width:280px; border-radius:12px;">
         <div style="margin-top:8px;"><strong>Android</strong></div>
      </div>

   </div>
