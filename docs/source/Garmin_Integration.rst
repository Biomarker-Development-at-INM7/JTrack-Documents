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

Configure on the Phone (JTrack Social)
+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

.. _garmin-pair:

Pairing after Enrollment
-------------------------------------------

After successful enrollment into a Garmin-enabled study, participants can pair their Garmin smartwatch directly inside the JTrack Social app by either responding to the popup or going to the Garmin Dashboard and clicking ``Pair``.
The popup will guide the user through the process.

The steps differ by platform: see :ref:`Android <garmin-android-pair>` and
:ref:`iOS <garmin-ios-pair>`.

After pairing, JTrack Social configures the Garmin device according to the study settings defined in JDash.

This includes:

- Enabled sensors
- Sampling intervals
- Supported collection settings

The configuration process may take several seconds.

Configure the Watch
-------------------------------------------

When starting a Garmin watch for the first time information about the user is being asked by the watch (age, gender, weight, height, etc.).
This is required by Garmin for internal Watch algorithms to function properly.
Occasionally, e.g. if a watch has not been set-up by a participant, an additional configuration of user settings on the watch is needed.
Therefore a configuration dialogue appears that asks for relevant information after a successful pairing. These get passed straight to the watch.

These profile values are passed to the watch so Garmin's internal algorithms can operate correctly. JTrack does not use them as research measurements or upload them as participant sensor records.

Unpairing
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

Sync to Phone
-------------------------------------------

Wearable data is first synchronized locally from the Garmin watch to the participant phone and then ingested from FIT into Core Data.

Synchronization can occur:

- Automatically in the background
- Whenever the app becomes active
- Manually using ``Sync to Phone``

The synchronization process downloads new recordings, processes both custom-logging and wellness FIT files, downsamples configured signals, and inserts the resulting records in batches. iOS may limit background execution time; JTrack therefore also retries this work in the foreground.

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

Firmware Update
-------------------------------------------

The Garmin Dashboard can detect and perform firmware updates made available through Garmin device services.

Participants may be prompted to update the watch firmware. Study staff should schedule updates so they do not interrupt an active measurement or synchronization.

.. note::

   Firmware updates are handled through Garmin device services and may require several minutes.

|

.. _garmin-android:

Android
+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

.. _garmin-android-pair:

Pair the Watch
-------------------------------------------

On Android, open **Garmin** from the main menu, scan for nearby watches, select the intended device, and choose **Connect selected watch**. Confirm that the pairing codes match. If Android requests a companion-device association, confirm the intended watch and then check its status. Companion registration is separate from sensor settings and does not guarantee uninterrupted background collection.

.. only:: language_de

   .. container:: screens

      .. image:: image/DE/Social/Android/garmin/SocialAndroidGarminEmptyDE.jpg
         :width: 280px

      .. image:: image/DE/Social/Android/garmin/SocialAndroidGarminSelectDE.jpg
         :width: 280px

      .. image:: image/DE/Social/Android/garmin/SocialAndroidGarminPairDE.jpg
         :width: 280px

      .. image:: image/DE/Social/Android/garmin/SocialAndroidGarminPairCompanionDE.jpg
         :width: 280px

      .. image:: image/DE/Social/Android/garmin/SocialAndroidGarminCompanionDE.jpg
         :width: 280px

      .. image:: image/DE/Social/Android/garmin/SocialAndroidGarminPairedDE.jpg
         :width: 280px

Configure the Watch
-------------------------------------------

On Android, the profile uses **age** rather than a birth date. Review height, weight, sex, dominant hand, date and time formats, and units, then choose **Save to Garmin watch** and wait for synchronization.

.. container:: screens

   .. image:: _static/AndroidGarminConfig.jpg
      :width: 280px

   .. only:: language_de

      .. image:: image/DE/Social/Android/garmin/SocialAndroidGarminCOnfig2DE.jpg
         :width: 280px

      .. image:: image/DE/Social/Android/garmin/SocialAndroidGarminConfigApplyDE.jpg
         :width: 280px

Garmin Dashboard
-------------------------------------------

The Garmin Dashboard is accessible from the main menu:

.. container:: screens

   .. image:: _static/AndroidGarminStart.jpg
      :width: 280px

   .. image:: _static/AndroidGarminOverview.png
      :width: 280px

On Android, the main-screen Garmin card distinguishes an ongoing watch synchronization from a completed connection state. Check the last synchronization time separately from the server upload.

.. only:: language_de

   .. container:: screens

      .. image:: image/DE/Social/Android/garmin/SocialAndroidMainGarminSyncDE.jpg
         :width: 280px

      .. image:: image/DE/Social/Android/garmin/SocialAndroidMainGarminDoneDE.jpg
         :width: 280px

Remove the Watch
-------------------------------------------

On Android, **Remove watch** removes the watch from JTrack, disables Garmin logging, and removes this app's companion association. The watch may remain paired in Android or Garmin system settings.

.. only:: language_de

   .. container:: screens

      .. image:: image/DE/Social/Android/garmin/SocialAndroidGarminUnpairDE.jpg
         :width: 280px

Firmware Update
-------------------------------------------

On Android, the firmware prompt lists available updates. **Queue update** schedules the download; the next Garmin synchronization needs internet access to complete correctly.

.. only:: language_de

   .. container:: screens

      .. image:: image/DE/Social/Android/garmin/SocialAndroidGarminFirmwareDE.jpg
         :width: 280px

Administrator Tools
-------------------------------------------

Garmin Settings, Live and Sleep Debug
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Android provides **Garmin Settings** for sensor switches and sampling frequencies, **Garmin Live** for current values, and **Garmin Sleep Debug** for inspecting already synchronized sleep files from the last eight days. Sleep-debug results are not saved in JTrack or uploaded. Sensor names and some diagnostic controls remain in English in the German app.

.. only:: language_de

   .. container:: screens

      .. image:: image/DE/Social/Android/garmin/SocialAndroidAdminGarminSettings1.jpg
         :width: 280px

      .. image:: image/DE/Social/Android/garmin/SocialAndroidAdminGarminSettings2.jpg
         :width: 280px

      .. image:: image/DE/Social/Android/garmin/SocialAndroidAdminGarminSettings3.jpg
         :width: 280px

      .. image:: image/DE/Social/Android/garmin/SocialAndroidAdminGarminLiveDE.jpg
         :width: 280px

      .. image:: image/DE/Social/Android/garmin/SocialAndroidAdminGarminSleepDE.jpg
         :width: 280px

Advanced and Console
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **Advanced** and **Console** tabs show the SDK status and the processing log,
as described for iOS in :ref:`garmin-advanced` and :ref:`garmin-console`.

.. container:: screens

   .. image:: _static/AndroidGarminAdvanced.jpg
      :width: 280px

   .. image:: _static/AndroidGarminConsole.jpg
      :width: 280px

|

.. _garmin-ios:

iOS
+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

.. _garmin-ios-pair:

Pair a Device
-------------------------------------------

.. container:: screen-text

   .. image:: image/Social/iOS/garmin/GarminAddDeviceEN.jpg
      :width: 320px
      :alt: Add device list with the study's models and the Other Garmin watch section

   .. container:: screen-text-body

      On iOS, open **Garmin** from the main menu and choose **Pair device** or **+**.
      Under **Add device**, select the model your study uses. Keep the device nearby,
      enable Bluetooth, and pair through JTrack rather than the iPhone Bluetooth
      settings or Garmin Connect.

      If the study allows other models, **Other Garmin watch** appears in its own
      section below the study's models. Use it only when the study team has asked you
      to. After pairing, JTrack checks whether the watch supports everything the
      study collects (see :ref:`garmin-compatibility-check`).

The pairing guide first asks whether the device is **Already set up** or
**New or reset**. The steps that follow depend on this choice and on the model.
The CIRQA Smart Band has only one path.

Every guide starts with the same two steps:

.. container:: screen-cards

   .. container:: card

      .. image:: image/Social/iOS/garmin/GarminPairBluetoothEN.jpg
         :width: 240px
         :alt: Pairing guide with the Already set up and New or reset choice, asking to enable Bluetooth and to pair in JTrack rather than in the iPhone settings or Garmin Connect

      Bluetooth must be on. Keep the device nearby and pair it in JTrack, not in
      the iPhone's Bluetooth settings or in Garmin Connect.

   .. container:: card

      .. image:: image/Social/iOS/garmin/GarminPairForgetEN.jpg
         :width: 240px
         :alt: Pairing guide asking whether the device was used before with this iPhone or Garmin Connect, with the steps to forget it

      If the device was used with this iPhone or Garmin Connect before, first
      open **Settings → Bluetooth** on the iPhone, tap ⓘ next to the device, and
      choose **Forget This Device**. If the device is set up in the Garmin Connect
      app, remove it there as well. A device never used with this iPhone needs
      nothing here.

.. _garmin-ios-pair-vivoactive:

Pair a vívoactive 6
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Already set up:** the guide draws each step on the watch. Press the
upper-right button, then open **Settings → Connectivity → Phone → Pair Phone**.
On older firmware, the path is **Settings → Connectivity → Pair Phone**; turn on
**Show older menu screenshots** in the guide to see those menus. Keep the watch
awake. When the watch shows a QR code, **do not scan it**: continue in JTrack.

.. container:: screens

   .. image:: image/Social/iOS/garmin/GarminPairButtonEN.jpg
      :width: 240px
      :alt: Pairing guide showing the upper-right watch button to press

.. container:: screens

   .. image:: image/Social/iOS/garmin/GarminPairMenuSettingsEN.jpg
      :width: 180px
      :alt: Watch illustration: scroll down and tap Settings

   .. image:: image/Social/iOS/garmin/GarminPairMenuConnectivityEN.jpg
      :width: 180px
      :alt: Watch illustration: tap Connectivity

   .. image:: image/Social/iOS/garmin/GarminPairMenuPhoneEN.jpg
      :width: 180px
      :alt: Watch illustration: tap Phone

   .. image:: image/Social/iOS/garmin/GarminPairMenuPairPhoneEN.jpg
      :width: 180px
      :alt: Watch illustration: tap Pair Phone, with the QR code note and the older menus switch

**New or reset:** hold the upper-right button until the watch turns on, and
choose your language on the watch. When the watch asks whether to pair a phone,
tap ✓. The watch then waits for the phone and may show a QR code. Leave this
screen open: neither the code nor a Garmin app is needed. Continue in JTrack.
The watch may mention online features; these need Garmin's own app, which the
study does not use, but the pairing itself is still needed for JTrack.

.. container:: screens

   .. image:: image/Social/iOS/garmin/GarminPairPowerOnEN.jpg
      :width: 180px
      :alt: Watch illustration: hold the upper-right button until the watch turns on

   .. image:: image/Social/iOS/garmin/GarminPairLanguageEN.jpg
      :width: 180px
      :alt: Watch illustration: choose the language

   .. image:: image/Social/iOS/garmin/GarminPairPromptEN.jpg
      :width: 180px
      :alt: Watch illustration: the watch asks whether to pair a phone; tap the check mark

   .. image:: image/Social/iOS/garmin/GarminPairWaitEN.jpg
      :width: 180px
      :alt: Watch illustration: the watch waits for the phone and may show a QR code

.. container:: screens

   .. image:: image/Social/iOS/garmin/GarminPairSearchEN.jpg
      :width: 240px
      :alt: Device search for a vívoactive 6 while no device has been found yet, with Start Scan

.. _garmin-ios-pair-cirqa:

Pair a CIRQA Smart Band
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. container:: screen-cards

   .. container:: card

      .. image:: image/Social/iOS/garmin/GarminPairCirqaChargeEN.jpg
         :width: 240px
         :alt: Pairing guide: connect CIRQA to its charging cable and USB power

      For the **CIRQA Smart Band**, connect the band to its charging cable and plug
      the cable into USB power.

   .. container:: card

      .. image:: image/Social/iOS/garmin/GarminPairCirqaLightEN.jpg
         :width: 280px
         :alt: Pairing guide: a flashing purple light means CIRQA is ready to pair

      A flashing purple light means the band is ready to pair. If it does not
      flash, press the button three times quickly.

.. container:: screens

   .. image:: image/Social/iOS/garmin/GarminPairCirqaSearchEN.jpg
      :width: 240px
      :alt: Device search for CIRQA while no device has been found yet, with Start Scan

.. _garmin-ios-pair-index:

Pair an Index S2 Scale
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. container:: screen-cards

   .. container:: card

      .. image:: image/Social/iOS/garmin/GarminPairScaleResetEN.jpg
         :width: 240px
         :alt: Pairing guide: wake the scale and briefly press RESET underneath, with the warning not to hold RESET

      **Already set up:** wake the scale, then press **RESET** underneath once,
      briefly, and wait until the scale shows pairing mode. Do not hold
      **RESET**: that resets the scale to factory settings and deletes its data.

   .. container:: card

      .. image:: image/Social/iOS/garmin/GarminPairScaleFreshEN.jpg
         :width: 240px
         :alt: Pairing guide: insert the batteries; a new scale starts in pairing mode

      **New or reset:** insert the batteries. A new scale starts in pairing mode
      by itself.

.. _garmin-ios-pair-other:

Pair Another Garmin Model
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. container:: screen-text

   .. image:: image/Social/iOS/garmin/GarminPairOtherFreshEN.jpg
      :width: 240px
      :alt: Pairing guide for another model: turn the device on and follow its first setup until it asks to pair a phone

   .. container:: screen-text-body

      **Already set up:** enable pairing mode as described in the instructions
      supplied with the model.

      **New or reset:** turn the device on and follow its first setup until it
      asks to pair a phone. Confirm that, but do not scan a QR code: continue in
      JTrack.

Search and Connect
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In the device search, wait for the intended device to appear; an empty search
screen is not a successful pairing. If a study limits the number or type of
paired devices, unpair an existing device or choose another permitted type.
After data collection has ended, **Data collection complete** appears and new
devices can no longer be paired for that enrollment.

.. only:: language_de

   .. image:: image/DE/Social/iOS/garmin/SocialGarminEmpty.png
      :width: 300px
      :align: center
      :alt: Garmin screen with no paired devices and the Pair device control

In the device list, select the **+** beside the study watch and wait while
**Connecting** is shown. If it is not listed, use **Start scan** and the
on-screen pairing-mode help before trying again.

If the iPhone still remembers the watch from an earlier pairing, pairing fails
and the app explains what to do: forget the watch in **Settings → Bluetooth**
on the iPhone, put the watch back into pairing mode, and start the scan again.

.. _garmin-compatibility-check:

Study Compatibility Check
-------------------------------------------

When a participant pairs a watch through **Other Garmin watch**, JTrack checks
the watch against every sensor the study collects. If the watch supports all of
them, setup continues without a prompt. Otherwise **Study compatibility** lists
each missing capability with its reason, for example that the model does not
support it or that it is not included in the Garmin licence. If the capabilities
cannot be read, the screen says that compatibility could not be checked.

- **Continue anyway** keeps the watch. JTrack accepts this model on this phone
  and turns on recording for it. The acceptance is cleared when the participant
  leaves the study.
- **Remove device** unpairs the watch so a supported model can be paired.

Check with the study team before continuing with a watch that lacks study
sensors; the missing data will not be collected.

.. Screenshot needed (EN + DE): Study compatibility screen with missing capabilities.

.. Maintainers: the Other Garmin watch entry appears when the study's Garmin
   wearable entry sets "other_models": true (missing means false), or when the
   study lists no specific models.

Configure the Watch
-------------------------------------------

.. container:: screen-text

   .. image:: _static/GarminDashboardConfigAfterPairing.png
      :width: 280px

   .. container:: screen-text-body

      .. note::

         Enter the requested birth year, height, weight, and biological sex, and review
         the date format, time format, and units. On iOS, use **Save to device** to apply
         the profile. The example values in the screenshot are not recommended settings.

.. _garmin-check-fit:

Check Fit
-------------------------------------------

**Check fit** confirms that the optical heart-rate sensor has a stable reading,
which means the device is worn properly. On iOS, it starts once after a new
pairing, when the device profile is saved or postponed with **Later**. It is also
available at any time from the device card on the main screen while the device
is connected.

.. container:: screen-cards

   .. container:: card

      .. image:: image/Social/iOS/garmin/GarminCheckFitMeasuringEN.jpg
         :width: 260px
         :alt: Check fit while measuring, with the wearing tips

      Put the device on and keep the arm still. The check reads live heart-rate data
      for up to one minute and continues automatically while the participant adjusts
      the device. The screen lists how to wear it:

      - Snug but comfortable, so it does not slide.
      - About one finger's width above the wrist bone.
      - The sensor on the back touches the skin.
      - Keep the arm still while checking.

   .. container:: card

      .. image:: image/Social/iOS/garmin/GarminCheckFitPassedEN.jpg
         :width: 260px
         :alt: Check fit result Worn correctly with the Done button

      **Worn correctly** means the sensor has good skin contact. If the fit cannot be
      confirmed within a minute, adjust the device and choose **Try again**; contact
      the study team if this keeps happening.

**Device not connected** means the device must be nearby and charged. The check
is offered only for devices with a heart-rate sensor. During pairing, **Skip
check** continues without it. Live streaming stops when the check closes, to
save battery.

.. _garmin-device-card:

Device Status on the Main Screen
-------------------------------------------

Each paired device has a card on the main screen. The first line shows one
status:

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Status
     - Meaning
   * - **Everything OK**
     - The device is connected and new data arrived from it within the last
       24 hours.
   * - **Waiting for first data**
     - The device is connected, but no data has been received from it yet.
   * - **Charging** / **Fully charged**
     - The device is connected and on the charger. **Fully charged** appears
       at 100 %.
   * - **Not on the wrist**
     - The device is connected, but it was not worn and not charging at the
       last sync.
   * - **No new data**
     - The device is connected, but no new data has arrived for more than
       24 hours. A **Help** button appears below the text.
   * - **Not reachable**
     - The phone cannot connect to the device.

If the study team has turned on **Watch often away from this phone**, a
disconnected device shows **Not nearby** or **Bring near phone soon** instead,
and **No new data** appears only after 3 days (see :ref:`garmin-often-apart`).
**Charging** and **Not on the wrist** come before **No new data**, because
they explain why no new data arrives.

Next to the device name, a small battery symbol shows the last battery level, for
example *82 %*. It is grey normally, orange at 30 % or below, and red at 15 % or
below. While the device is not connected, the last known level is shown dimmed.
The level is read after each sync; a device that has never been read shows no
battery symbol.

.. container:: screen-text

   .. image:: image/Social/iOS/garmin/GarminCardChargingEN.jpg
      :width: 300px
      :alt: Device card showing Charging with a green battery symbol and Data sent

   .. container:: screen-text-body

      Garmin does not report charging directly, so JTrack treats a rising battery
      level as charging. While the device is connected and charging, the battery
      symbol shows a green lightning bolt. While the main screen is open, the app
      reads the battery level about once a minute, so a device put on the charger
      shows as charging within a few minutes. The charging state is shown only while
      the last battery reading is less than 10 minutes old.

**Battery notifications:** JTrack sends a notification when a connected
device's battery drops to 25 % and again at 10 %. When a device on the charger
reaches 100 %, a notification says that it is fully charged and reminds the
participant to put it back on.

While the device is connected, a short line below its name shows when data last
came from the device and whether it has been **sent** or is still **sending**,
for example *Data 12 min ago · sent*. Right after waiting data has been uploaded,
the line briefly shows **Data sent**.

The button on the right depends on the connection:

.. container:: screen-cards

   .. container:: card

      .. image:: image/Social/iOS/garmin/GarminCardOKEN.jpg
         :width: 400px
         :alt: Device card showing Everything OK, the battery level, and the Check fit button

      **Connected:** **Check fit** opens the :ref:`fit check <garmin-check-fit>`.

   .. container:: card

      .. image:: image/Social/iOS/garmin/GarminCardNotReachableEN.jpg
         :width: 400px
         :alt: Device card showing Not reachable with the Try again button

      **Not reachable:** **Try again** opens the help screen and starts reconnecting
      at once. If the device answers and data arrives, the screen closes by itself.

On small iPhones or with large text sizes, the card uses a smaller device image.
With the largest accessibility text sizes, it shows no image, and the button
spans the full width below the text.

.. container:: screen-cards

   .. container:: card

      .. image:: image/Social/iOS/garmin/GarminNotReachableHelpEN.jpg
         :width: 280px
         :alt: Device not reachable help screen with the checks, the Garmin Connect warning, and Try again while reconnecting

      **Device not reachable** lists what to check for the device:

      - Bluetooth is on. The app shows this live; if Bluetooth is off, turn it on in
        the iPhone settings.
      - The device is within a few metres of the iPhone.
      - A watch is awake: press any button on the watch. A CIRQA band is charged:
        briefly connect it to the charging cable.

      If the Garmin Connect app is installed on the iPhone, the screen also warns
      that it can take over the connection, so JTrack receives no data. Close
      Garmin Connect or ask the study team what to do.

   .. container:: card

      .. image:: image/Social/iOS/garmin/GarminNotReachableSuccessEN.jpg
         :width: 280px
         :alt: Device not reachable help screen after Try again, reporting Connected. Data received.

      **Try again** reports whether the device was reached and data received. If
      it still does not work, contact the study team.

.. _garmin-often-apart:

Watch Often Away from This Phone
-------------------------------------------

Some participants are often away from the phone that collects their data, for
example when a household shares one phone. Study staff can then turn on
**Watch often away from this phone** under **Administration → General →
Garmin**. The setting applies to all paired Garmin devices on this phone,
takes effect immediately, and is reset when the participant leaves the study.

With the setting on:

- A disconnected device shows a grey **Not nearby** status instead of the red
  **Not reachable**. The line with the time of the last data stays visible, and
  **Try again** is shown in grey. Data is transferred the next time the device
  is near the phone.
- After 5 days without a transfer, the card shows an orange **Bring near phone
  soon**, so the device's storage does not fill up. **Try again** is then shown
  in blue again.
- **No new data** appears only after 3 days without new data, instead of
  24 hours.
- Wear reminders address the household instead of the wearer.

The 5-day limit is a safety margin. How long a device can store data depends on
the model and on the sensors the study records; beat-to-beat intervals fill it
fastest.

.. image:: image/Social/iOS/garmin/GarminAdminOftenApartEN.jpg
   :width: 400px
   :align: center
   :alt: Garmin section of the general administration settings with the Watch often away from this phone switch and its explanation

.. Screenshot needed (EN + DE): device card with Not nearby and with Bring near phone soon.

**Wear reminders:** if a paired device has been off the wrist for at least
30 minutes and is not charging, JTrack sends a notification asking to put it
back on. It repeats at
most every 3 hours and not between 22:00 and 07:00. With **Watch often away from
this phone** on, the notification asks to make sure the person taking part in
the study puts the device back on.

.. _garmin-summaries:

Summaries
-------------------------------------------

The participant data summary gives participants a simple overview of their own
wearable data on the main screen: sleep, steps, resting heart rate, and other
values the study collects. It is meant for participants who would like some
basic feedback from the device they wear for the study. This matters most for
devices without a display, such as the **CIRQA Smart Band**, which otherwise
show participants none of their data.

The summary shows general activity and wellness information. It is not
intended for diagnosis, treatment, or the monitoring of a health condition,
gives no medical advice, and sends no alerts. For this reason, participants
cannot switch it on themselves: only study staff can enable it in the
protected administration area, and only if the study protocol allows it.

.. _garmin-summaries-admin:

Enable the Summary (Study Staff)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. container:: screen-text

   .. image:: image/Social/iOS/garmin/GarminAdminSummaryEN.jpg
      :width: 280px
      :alt: Garmin section of the general administration settings with Data summary for participants switched on, the default values, and switches for optional values

   .. container:: screen-text-body

      Open **Administration → General** and switch on **Data summary for
      participants** in the **Garmin** section. The summary is off by default.
      The help icon next to the switch opens this section of the documentation.

      **Shown by default** lists the values that always appear, as far as the
      study collects them: sleep, steps, resting heart rate, Body Battery, and
      weight. Below, switch on further values for the summary, such as heart
      rate, stress, blood oxygen, breathing, skin temperature, or the scale's
      body measurements. Only values that the study collects are listed.

      The summary is kept on this phone only, for 14 days. It is deleted when the
      setting is switched off or when the participant leaves the study. When the
      setting is switched on, the summary is filled from data that is still
      waiting to be sent.

.. note::

   Seeing their own data can change how participants behave, for example how
   much they move or how long they sleep. Decide with the study protocol
   whether the summary is appropriate, and switch it on only if the study
   allows it.

.. _garmin-summaries-participant:

What Participants See
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. container:: screen-text

   .. image:: image/Social/iOS/garmin/GarminSummaryMainEN.jpg
      :width: 260px
      :alt: Main screen with the device card and the summary card showing the last week's steps, resting heart rate, and sleep

   .. container:: screen-text-body

      The summary appears in the lower part of the main screen. It has three
      tabs:

      - **Last week:** the averages of the past days.
      - **Today:** today's values compared with the participant's usual values.
      - **Live:** current values from the connected device.

      The summary fills up with each transfer from the device. **Show more**
      opens the full view with charts.

.. container:: screen-cards

   .. container:: card

      .. image:: image/Social/iOS/garmin/GarminSummaryTodayEN.jpg
         :width: 280px
         :alt: Today tab with steps and resting heart rate still lacking data for a comparison, and last night's sleep marked As usual

      **Today** compares each value with the average of the earlier days, for
      example **As usual**, **Higher than usual**, or **Lower than usual**. For
      steps, it compares the count so far with the usual count by this time of
      day. Until there is enough data, it shows **Not enough data yet to
      compare**.

   .. container:: card

      .. image:: image/Social/iOS/garmin/GarminSummaryLiveEN.jpg
         :width: 280px
         :alt: Live tab with current heart rate, today's steps, and Body Battery

      **Live** shows current values, such as heart rate, today's steps, and Body
      Battery, while the device is connected. Live data runs only while this tab
      is open, to save the device's battery.

   .. container:: card

      .. image:: image/Social/iOS/garmin/GarminSummaryFirstDaysEN.jpg
         :width: 280px
         :alt: Summary with only the Today and Live tabs during the first days

      **Last week** appears once about three days of data have been collected.
      Before that, the summary shows only **Today** and **Live**.

Full View
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Show more** opens the full view for the device, with the same three tabs.

.. container:: screen-cards

   .. container:: card

      .. image:: image/Social/iOS/garmin/GarminSummaryDetailWeekEN.jpg
         :width: 240px
         :alt: Full view, Last week tab, with charts of sleep stages, steps, and resting heart rate per day

      **Last week** shows a chart for each value over the past seven days, such
      as sleep with its stages, steps, and resting heart rate.

   .. container:: card

      .. image:: image/Social/iOS/garmin/GarminSummaryDetailTodayEN.jpg
         :width: 240px
         :alt: Full view, Today tab, with last night's sleep stages, today's steps per hour, and today's resting heart rate

      **Today** shows last night's sleep stages compared with the usual sleep
      duration, today's steps by hour, and today's averages.

   .. container:: card

      .. image:: image/Social/iOS/garmin/GarminSummaryDetailLiveEN.jpg
         :width: 240px
         :alt: Full view, Live tab, with a heart-rate curve, today's steps, Body Battery, and resting heart rate

      **Live** shows a curve of the current heart rate together with today's
      steps, Body Battery, and resting heart rate.

Garmin Dashboard
-------------------------------------------

.. container:: screen-cards

   .. container:: card

      .. image:: _static/SocialMenuEN.jpg
         :width: 280px

      Open the Garmin Dashboard from **Garmin** in the main menu.

   .. container:: card

      .. image:: _static/GarminDashboardParticipantEN.jpg
         :width: 280px

      It provides an overview of:

      - Paired devices
      - Battery level
      - Connection state
      - Last synchronization
      - Local wearable data status
      - Synchronization and upload progress

Compare the **Last sync** and **Last sent** timestamps: retrieving data from the
watch and uploading it to the server are separate steps. **New data available**
can appear even after a synchronization has completed.

**Watch data up to date** describes the current pending-data state; it does not
mean that the watch has never collected data. Use **Device Config** to review
the watch profile. **Sync all devices** retrieves wearable recordings;
**Send all data** uploads locally stored wearable data. These are separate
steps from the Bluetooth connection state.

The dashboard also provides manual synchronization and device management functionality.

Unpair a Device
-------------------------------------------

.. container:: screen-cards

   .. container:: card

      .. image:: _static/GarminUnpairEN.jpg
         :width: 280px

      On iOS, the unpair confirmation warns when the device still has unsent data.
      Data already saved on the phone is kept for upload, but data still on the
      device may not be collected after unpairing. If unpairing fails, try again.

   .. container:: card

      .. image:: _static/GarminDashboardUnconnected.png
         :width: 280px

      Status after unpair

.. note::
   The app cannot override iOS Bluetooth settings. To remove the system-level Bluetooth association, open ``Settings -> Bluetooth`` on the iPhone and remove the Garmin watch manually.

Sync Pop-ups
-------------------------------------------

.. container:: screen-cards

   .. container:: card

      .. only:: language_de

         .. image:: image/DE/Social/iOS/overview/SocialMainSyncDE.jpg
            :width: 300px
            :alt: Synchronization popup showing progress and an explanation of firmware or larger Garmin transfers

      .. only:: language_en

         .. image:: _static/GarminSave.png
            :width: 280px

      On iOS, the synchronization popup shows percentage progress and explains that
      firmware transfers or larger Garmin recordings may take a few minutes. Keep
      the watch nearby and let the operation finish before checking the timestamps.

   .. container:: card

      .. image:: image/Social/iOS/garmin/GarminStartupCheckEN.jpg
         :width: 280px
         :alt: Main screen with the Checking pop-up for the paired device and the note that firmware or larger Garmin transfers may take a few minutes

      When the app starts, it first shows **Checking** with the device name and the
      same note while it reconnects to the paired device.

.. only:: language_en

   .. image:: _static/GarminSend.png
      :width: 350
      :align: center

Firmware Update
-------------------------------------------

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

.. image:: _static/GarminFirmwareUpdate.png
   :width: 350
   :align: center

.. only:: language_de

   .. image:: image/DE/Social/iOS/garmin/SocialGarminPairedFirmwareDE.PNG
      :width: 300px
      :align: center
      :alt: Paired Garmin dashboard displaying firmware version, battery level, and synchronization and sent timestamps

.. _garmin-admin-tools:

Administrator Tools
-------------------------------------------

.. container:: screen-text

   .. image:: image/Social/iOS/garmin/GarminAdminDashboardEN.jpg
      :width: 300px
      :alt: Administrator Garmin dashboard with functionality check, Garmin data, and help icons in the navigation bar

   .. container:: screen-text-body

      On iOS, open **Administration → Garmin Debug** for the protected diagnostics.
      Some **Advanced** and **Console** controls remain in English even when the app
      language is German; use their displayed labels. These tools are for study staff,
      not routine participant actions.

      In this administrator view, two icons in the navigation bar open the
      :ref:`functionality check <garmin-functionality-check>` (stethoscope) and the
      :ref:`Garmin data <garmin-data-dashboard>` dashboard (chart).

.. _garmin-functionality-check:

Functionality Check
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. container:: screen-text

   .. image:: image/Social/iOS/garmin/GarminCheckStartEN.jpg
      :width: 280px
      :alt: Functionality check with device selection, last check result, and Start check

   .. container:: screen-text-body

      The **Functionality check** tests one paired device from end to end. It takes
      about two to three minutes and is safe during a running study. The participant,
      or the staff member testing the device, wears it, moves the arm, and walks about
      20 steps during the live test. Choose **Start check**; **Cancel check** stops it,
      and **Run again** repeats it. The screen shows when the last check ran.

      The result shows the number of passed items, warnings, and failures, grouped
      into four sections:

.. container:: screen-cards

   .. container:: card

      .. image:: image/Social/iOS/garmin/GarminCheckLiveCountdownEN.jpg
         :width: 230px
         :alt: Live test countdown with Cancel check and the passed Device section

      **Device:** connection, battery level, and firmware. A low battery or a
      pending firmware update is a warning; during a firmware update, run the check
      afterwards.

   .. container:: card

      .. image:: image/Social/iOS/garmin/GarminCheckStudySetupEN.jpg
         :width: 230px
         :alt: Study setup section with each study sensor enabled for recording on the device

      **Study setup:** whether each study sensor is supported by the model, included
      in the Garmin licence, and enabled for recording on the device. Without a study
      configuration, the check covers everything the device supports.

   .. container:: card

      .. image:: image/Social/iOS/garmin/GarminCheckLiveSensorsEN.jpg
         :width: 230px
         :alt: Live sensors section with received values and sensors still receiving data

      **Live sensors:** whether live values arrive during a countdown, for example
      heart rate with a stable lock, movement, and counted steps. Some sensors need
      more time or stillness before they report a valid value.

**Recording and sync:** whether a sync from the device succeeds and new
recorded data was saved. If no new data was saved, wear the device longer and
check again.

.. _garmin-data-dashboard:

Garmin Data and Sync Log
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Garmin data** shows what happened during recent syncs and what is still
waiting on the phone.

.. container:: screen-cards

   .. container:: card

      .. image:: image/Social/iOS/garmin/GarminDataSyncsEN.jpg
         :width: 300px
         :alt: Garmin data with the sync chart of the last 7 days and the list of syncs with trigger and result

      **Syncs (last 7 days):** a chart of syncs, coloured by what started them:
      **App start**, **App opened**, **Background task**, **Watch reconnected**,
      **Manual**, **Pairing**, **Functionality check**, or **Leaving study**. Expand
      an entry in the list below the chart to see how long the sync took, the data
      points per sensor with the time span they cover, and the result: **Complete**,
      **Incomplete**, **Failed**, **Skipped**, or **Interrupted**.

   .. container:: card

      .. image:: image/Social/iOS/garmin/GarminDataUnsentEN.jpg
         :width: 300px
         :alt: Unsent data on this phone with one chart per sensor

      **Unsent on this phone:** one chart per sensor of the data not yet sent to the
      server. Large series show only the newest data points; text values are listed
      but not plotted.

Syncs are recorded only from the app version that introduced this dashboard;
earlier syncs do not appear.

Overwrite Watch Configuration
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. container:: screen-text

   .. image:: _static/GarminAdminConfigEN.jpg
      :width: 280px

   .. container:: screen-text-body

      Administrators can overwrite the active Garmin watch configuration directly from the app via the ``Config`` tab in the Garmin administration dashboard.
      The device card also offers **Device configuration**.

      This allows updated user settings (age, gender, weight, height, etc.) for improved accuracy of Garmin measurements.

.. note::

    It may take some time for these changes to be properly applied to the Garmin watch.

.. _garmin-status-messages:

Status Messages and Counters
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Open **Messages** on the Garmin dashboard to inspect connection errors and the
last completed synchronization and data send. Read each timestamp separately:
a connection error can coexist with a successful earlier transfer. Sensor
counters accumulate **since counting began**; they do not represent the current
number of records stored on the phone or the number still awaiting upload.

.. image:: image/Social/iOS/garmin/GarminAdminMessagesEN.jpg
   :width: 300px
   :align: center
   :alt: Garmin messages showing completed transfers, timestamps, and cumulative sensor counters

.. _garmin-sleep-history:

Stored Sleep History
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. container:: screen-text

   .. image:: image/Social/iOS/garmin/GarminAdminSleepEN.jpg
      :width: 300px
      :alt: Garmin sleep history with week/day/eight-hour views, nightly details, and sleep stages

   .. container:: screen-text-body

      The **Sleep** tab shows locally stored sleep history, including data already
      sent, limited to enrollment through study end. **Refresh sleep data** reads the
      local database; it does not fetch new data from the watch. Switch between week,
      day, and eight-hour views and tap a night for details. Nights are assigned to
      their start date. Missing data remain blank and incomplete sleep phases grey;
      neither should be treated as proof that no sleep occurred.

.. _garmin-advanced:

Advanced SDK Status
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. container:: screen-text

   .. image:: _static/GarminAdminAdvancedEN.jpg
      :width: 280px

   .. container:: screen-text-body

      The Garmin Dashboard includes advanced SDK status information for debugging and monitoring via the ``Advanced`` tab. These controls are available independently of the normal participant workflow.

      Available information includes:

      - SDK initialization state
      - Bluetooth connection state
      - Device readiness
      - FIT ingestion and local-data state
      - Effective study configuration

.. _garmin-console:

Console Logging for Debugging
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. container:: screen-text

   .. image:: _static/GarminAdminConsoleEN.jpg
      :width: 280px

   .. container:: screen-text-body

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
