=====================
JTrack Social
=====================

JTrack Social is available for **Android** and **iOS**:

- In the `Google Play Store <https://play.google.com/store/apps/details?id=inm7.JTrack.JTrack_Social>`__
- In `Apple's App Store <https://apps.apple.com/de/app/jtrack-social/id1645319896>`__


Prerequisites
+++++++++++++

.. list-table:: Minimum operating-system requirements
   :header-rows: 1
   :widths: 50 50

   * - Android
     - iOS
   * - Android 14 or later
     - iOS 16 or later

.. note::

   JTrack Social 2.47 was the last version supporting iOS 15. For a new
   installation, use a phone meeting the current minimum requirements above.

- Your study coordinator has provided you with a **QR code** to join the study.
- A stable internet connection is required during the initial setup.

For settings that improve background collection and participant compliance,
see :ref:`Compliance Optimization for JTrack Social <compliance-social>`.

.. container:: quick-box plain

   **Set up your phone:**

   - :ref:`Android installation and setup <jtrack-social-android>`
   - :ref:`iOS installation and setup <jtrack-social-ios>`

.. _social-sensors:

What JTrack Social records
++++++++++++++++++++++++++

The exact data collected depends on the :ref:`study configuration <jdash-studies>`.
Records use pseudonymous study identifiers. Sensor availability differs between
platforms; see the :ref:`Android and iOS comparison <sensor-comparison>`.
Common JTrack Social modules record the following types of information:

.. note::
   Not every study enables every module. JTrack Social only records the sensors and permissions :ref:`configured <create-study>` for that study.

Location
--------

- Relative location coordinates and timestamps. When configured, location
  coordinates are transformed on the device before storage; these remain
  study records associated with pseudonymous identifiers.
- These data can be used to estimate mobility patterns such as time spent at places, distance covered, and changes in daily routines.

Application Usage
-----------------

- The app name or app category, together with timestamps and foreground usage duration.
- This is used to measure general usage patterns, not the content inside apps.

Activity Recognition
--------------------

- Motion-state labels reported by the phone, such as walking, running, still, cycling, or being in a vehicle, depending on device support.
- The app records the recognized state and when it changed.

Accelerometer
-------------

- Raw movement values on the x, y, and z axes.
- On iOS and Android, raw accelerometer recording is restricted to configured **Active Labeling** tasks; passive accelerometer monitoring is not supported.
- The apps use the most suitable platform background API available so a running task can continue when the participant briefly opens another app.

Gyroscope
---------

- Raw rotation-rate values on the x, y, and z axes.
- Raw gyroscope recording is restricted to configured **Active Labeling** tasks and is not used for passive monitoring.

Pedometer
---------

- Step counts over time.
- This can be used to summarize walking activity or daily movement volume.

Lock and Unlock Events
----------------------

- Screen lock and unlock events, and on some devices the time spent in each state.
- These events help describe phone availability and interaction patterns.

Audio
-----

- If the study enables audio capture, the app can record microphone input during defined periods or active-labeling tasks.
- Audio collection is study-specific and should always be described in the study consent materials.

.. _social-permissions:

Sensor Permissions
------------------

Permissions depend on the configured sensors and the phone platform.
Follow the :ref:`Android permission instructions <social-permissions-android>`
or :ref:`iOS permission instructions <social-permissions-ios>`. The shared
:ref:`Application Permissions <application-permissions>` reference explains
what each permission is used for.

.. _social-active-labeling:

Active Labeling
---------------

Active Labeling records sensor data while participants perform a named task,
such as walking or brushing teeth. The recording includes the task name,
time, duration, and the sensors enabled for that task. Audio is included only
when configured in the study. Data is stored on the phone until it can be
uploaded to the study server.

Follow the :ref:`Android task instructions <active-labeling-android>` or
:ref:`iOS task instructions <active-labeling-ios>`. Researchers configure tasks
and preparation instructions in :ref:`JDash Active Tracking <active-tracking>`.
Use clear task names and follow the study team's duration and preparation
instructions consistently.

.. _jtrack-social-android:

Android
+++++++

Install & Join the Study
------------------------


1. Install the App
~~~~~~~~~~~~~~~~~~

.. container:: screen-text

   .. image:: image/Social/social_1.png
      :width: 260px
      :alt: JTrack Social listing in Google Play

   .. container:: screen-text-body

      1. Open `JTrack Social on Google Play <https://play.google.com/store/apps/details?id=inm7.JTrack.JTrack_Social>`__.
      2. Install **JTrack Social** from its store page.

2. Join the Study
~~~~~~~~~~~~~~~~~

Android supports both enrollment methods, just like iOS:

- **Scan a QR code:** tap **Join study**, allow camera access, and scan the
  code supplied by your study team, as illustrated below.
- **Enter a Subject ID / username:** press and hold the enrollment button
  (**Join study** / **Enroll to study**) for several seconds. Enter the
  identifier supplied by your study team and follow the prompts. No QR-code
  scan is needed for this method.

**Enrollment by QR code**

.. container:: screen-cards

   .. container:: card

      .. image:: image/Social/social_2.png
         :width: 260px
         :alt: Android welcome screen with the Join study control highlighted

      1. Open **JTrack Social** and tap **Join study**.

   .. container:: card

      .. image:: image/Social/social_3.png
         :width: 100%
         :alt: Android camera permission prompt used during QR-code enrollment

      2. When prompted, allow **Camera** access so the app can scan your study QR code.

3. Use your device camera to scan the **QR code** provided by your study team.

.. important::
   For study setup and QR-code generation, see :ref:`Studies in JDash <jdash-studies>`.

Check Enrollment
~~~~~~~~~~~~~~~~

After enrolling by QR code or manual entry, check that the app opens its main screen
and lets you continue through the requested settings rather than returning
to the welcome/enrollment screen.
The screenshot under **Background Settings** shows the main app
behind the battery-settings prompt. Complete the permissions below
and confirm that battery use is **Unrestricted**.

.. container:: screen-text

   .. image:: image/Social/AndroidMainMenu.png
      :width: 260px
      :alt: Android Main Menu for enrolled subjects

   .. container:: screen-text-body

      You should be able to access the menu and see all important enrollment details.

If you remain on the welcome screen or setup cannot be completed, follow the
:ref:`Android troubleshooting steps <social-troubleshooting-android>`. The
study team can verify that data is arriving in
:ref:`JDash Compliance Monitoring <jdash-compliance-monitoring>`.

.. _social-permissions-android:

Permissions
-----------

Only sensors enabled in the :ref:`study configuration <jdash-studies>`
request access. The following screenshots and settings apply to Android.
For the shared permission reference, see
:ref:`Application Permissions <application-permissions>`.


.. only:: language_de

   Use **Permission Check** in the main menu to review the permissions required by your study. Follow the requested Android prompts; a confirmation appears when all required permissions have been granted. Allow notifications so the app can show study and recording status.

   .. container:: screens

      .. image:: image/DE/Social/Android/permissions/SocialAndroidPermDE.jpg
         :width: 220px

      .. image:: image/DE/Social/Android/permissions/SocialAndroidNotiDE.jpg
         :width: 220px

      .. image:: image/DE/Social/Android/permissions/SocialAndroidPermCheckDE.jpg
         :width: 220px


Background Settings
~~~~~~~~~~~~~~~~~~~

After enrollment, the app may prompt you to adjust Android system settings so background data collection can run reliably.

.. container:: screen-cards four

   .. container:: card

      .. image:: image/Social/social_4.png
         :width: 220px
         :alt: Android main app behind a prompt to open battery settings

      1. Tap the in-app button to open the **App settings** screen.

   .. container:: card

      .. image:: image/Social/social_6.png
         :width: 220px
         :alt: Android app settings showing Remove permission and free up space

      2. **Disable** **Remove permission and free up space**.

   .. container:: card

      .. image:: image/Social/social_5.png
         :width: 220px
         :alt: Android battery optimization settings for JTrack Social

      3. Open **Battery optimization** and set JTrack Social to **Unrestricted**.

   .. container:: card

      .. image:: image/Social/social_7.png
         :width: 220px
         :alt: Android battery setting with Unrestricted selected

      4. Confirm **Unrestricted** is selected so Android does not limit the app.


.. only:: language_de

   Android may offer a direct confirmation to stop battery optimization. Confirm it, then follow any additional manufacturer-specific settings, such as the Samsung prompt. In app settings, disable automatic permission removal when the app is unused; the screenshots show the enabled setting followed by the required disabled setting.

   .. container:: screens

      .. image:: image/DE/Social/Android/permissions/SocialAndroidPermBatteryDE.jpg
         :width: 220px

      .. image:: image/DE/Social/Android/permissions/SocialAndroidPermSamsungDE.jpg
         :width: 220px

      .. image:: image/DE/Social/Android/permissions/SocialAndroidManageOnDE.jpg
         :width: 220px

      .. image:: image/DE/Social/Android/permissions/SocialAndroidManageOffDE.jpg
         :width: 220px


.. tip::
   These settings help prevent Android from stopping the app in the background, which can interrupt data collection.

Audio Sensor
~~~~~~~~~~~~

- Allows the app to record microphone input when audio collection is enabled in the study.
- On some devices, the app may also request storage or media access so recordings can be saved locally before upload.

.. container:: screen-cards

   .. container:: card

      .. image:: image/Social/social_8.png
         :width: 240px
         :alt: Android microphone permission prompt

      1. Allow **Microphone** access.

   .. container:: card

      .. image:: image/Social/social_9.png
         :width: 240px
         :alt: Android file and storage permission prompt

      2. If requested, allow **File/Storage** access so recordings can be saved.

Location Sensor
~~~~~~~~~~~~~~~

.. container:: screen-text

   .. image:: image/Social/social_10.png
      :width: 240px
      :alt: Android location permission prompt

   .. container:: screen-text-body

      - Enables location capture based on the :ref:`study configuration <jdash-studies>`.
      - For how location is represented in study records, see
        :ref:`What JTrack Social records <social-sensors>`.

      Allow the location permission when prompted.


.. only:: language_de

   .. container:: screen-text

      .. image:: image/DE/Social/Android/permissions/SocialAndroidBGLocationDE.jpg
         :width: 240px

      .. container:: screen-text-body

         For background location collection, first grant location access while using the app, then follow the background-location prompt to Android settings and select **Allow all the time**.


Application Usage Sensor
~~~~~~~~~~~~~~~~~~~~~~~~

- Collects app usage statistics, such as which apps are used and for how long.
- On Android, this usually requires enabling **Usage access** manually.


.. only:: language_de

   .. container:: screen-text

      .. image:: image/DE/Social/Android/permissions/SocialAndroidPermAppUsageDE.jpg
         :width: 240px

      .. container:: screen-text-body

         The app explains why usage access is needed. Tap **Go to settings**, then enable access for JTrack Social as described below.


To enable it on Android:

1. Open **Usage access** settings.
2. Select **JTrack Social**.
3. Enable the permission.

.. image:: image/Social/social_11.png
   :width: 100%
   :align: center
   :alt: Android Usage access setup screens for JTrack Social

.. note::
   This module does **not** collect message contents, typed text, or other in-app content. It records general usage patterns only.

Activity Recognition Sensor
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. container:: screen-text

   .. image:: _static/social_12.png
      :width: 240px
      :alt: Android activity recognition permission prompt

   .. container:: screen-text-body

      - Detects basic physical activity states such as walking, running, or stillness.
      - Depending on the phone, the permission may appear as **Activity recognition** or another motion-related system prompt.

      Allow **Activity recognition** when prompted.


.. only:: language_de

   If Garmin is configured for the study, allow the nearby-device permissions requested for finding and connecting a watch. Depending on Android version, device discovery may also require location access. A Garmin card on the main screen indicates whether a watch is paired; it does not by itself confirm that all permissions or setup steps are complete.

   .. container:: screens

      .. image:: image/DE/Social/Android/garmin/SocialAndroidPermGarminDE.jpg
         :width: 240px

      .. image:: image/DE/Social/Android/overview/SocialAndroidMainEmptyDE.jpg
         :width: 240px


.. _active-labeling-android:

Active Labeling
---------------

The screenshots below show the Android task interface. For the shared
recording model and upload behavior, see
:ref:`Active Labeling overview <social-active-labeling>`.


Use *Active Labeling* to mark what you are doing in real time. This helps the study link sensor data with the correct activity.

Overview
~~~~~~~~

- The home screen shows **Recently completed activities** and the large **Play/Stop** control.
- Use **+** to pick or create an activity, or **>** to load the next scheduled one.
- Some tasks display a short instruction and a preparation countdown before starting.

Step-by-Step
~~~~~~~~~~~~

1) Open the Activity Screen
^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. container:: screen-text

   .. image:: image/Social/active_label_01.jpg
      :width: 240px
      :alt: JTrack Social home screen with recent activities and Play button

   .. container:: screen-text-body

      You will see your recent tasks and the main control.

2) Add or Select an Activity
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. container:: screen-cards

   .. container:: card

      .. image:: image/Social/active_label_02.jpg
         :width: 240px
         :alt: New Activity dialog for choosing an activity name and optional duration

      Tap the **+** button to add or select a task. In the **New Activity** dialog:

      - **Enter activity**: type the activity name, for example *task 1*
      - **Duration in seconds (optional)**: set a fixed length if your study requires it, otherwise leave it empty
      - **Record Audio**: enable this only if your study instructs you to capture audio

      Tap **Add**.

   .. container:: card

      .. image:: image/Social/active_label_03.jpg
         :width: 240px
         :alt: Activity name suggestions appearing under the text field

      As you type, suggestions may appear. Tap one to select it.

3) Read the Task Instruction
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. container:: screen-text

   .. image:: image/Social/active_label_04.jpg
      :width: 240px
      :alt: Instruction dialog for the selected task

   .. container:: screen-text-body

      Some studies display a brief instruction popup for the selected task. Tap **OK** to continue.

4) Wait for the Preparation Countdown
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. container:: screen-text

   .. image:: image/Social/active_label_05.jpg
      :width: 240px
      :alt: Preparation countdown dialog before task begins

   .. container:: screen-text-body

      If your :ref:`study uses a preparation phase <jdash-studies>`, you will see a countdown. The task starts automatically when the countdown, and any beeps, finish.

5) Start and Stop the Task
^^^^^^^^^^^^^^^^^^^^^^^^^^

.. container:: screen-text

   .. only:: language_de

      .. image:: image/DE/Social/Android/active-labeling/SocialAndroidActiveEndDE.jpg
         :width: 240px

   .. container:: screen-text-body

      - Press the **Play** button to start. The timer and progress bar will run.
      - Press the **Stop** button to end the task.
      - When finished, the task appears under **Recently completed activities** with a timestamp.

Notes and Tips
~~~~~~~~~~~~~~

- Notifications such as **Main service started** or **Acceleration service started** confirm that background sensors are running.
- If you enabled **Record Audio**, Android may show a temporary green microphone indicator while recording.
- If you entered a fixed duration, the task ends automatically when the timer completes.
- To repeat a task, either use **>** to load the next task or tap **+** to choose the activity again.

UI Troubleshooting
~~~~~~~~~~~~~~~~~~

- **Cannot find the + button**: Scroll slightly if the Play button covers screen elements on small displays.
- **No suggestions appear**: Type the full name or create the activity once so future entries can suggest it.
- **Audio toggle missing**: Your study may not require audio. Follow only the options shown in your app.

.. _social-in-clinic-mode:

In-Clinic Mode
--------------

In-Clinic Mode lets study staff manage participants and their wearables from
one on-site Android smartphone or tablet. Participants use a compatible
smartwatch or smartband while staff handle enrollment, device setup,
synchronization, and uploads from the central device. The screenshots below
show a Garmin workflow.

**Manage participants and watches**

.. container:: screen-text

   .. image:: image/Social/AndroidClinicView.png
      :width: 260px
      :alt: Clinic dashboard with participant and watch cards, search, connection and pending-upload filters, and Sync controls

   .. container:: screen-text-body

      The **Clinic** screen lists saved participants and their paired watches.
      Use search to find a participant or watch, or filter by **All watches**,
      **Connected**, or **Pending upload**. Each card shows the connection state,
      last watch synchronization, and server-upload time.

**Add a participant**

.. container:: screen-text

   .. image:: image/Social/AndroidClinicAdd.png
      :width: 260px
      :alt: Add participant screen with Scan QR code and Register and load sensor settings

   .. container:: screen-text-body

      Tap **+ Add participant**, scan the participant's QR code, and check the
      participant and server details. Then select **Register and load sensor
      settings** to retrieve the study's Garmin configuration before pairing.
      The screen notes that this does not replace normal-mode enrollment.

**Pair and configure the watch**

.. container:: screen-text

   .. image:: image/Social/AndroidClinicSetupWatch.png
      :width: 260px
      :alt: Pair watch screen showing participant and study details, requested sensors, profile fields, watch selection, and Set up watch

   .. container:: screen-text-body

      On **Pair watch**, verify the participant, study, and requested sensors.
      Complete the participant profile for the watch, place the intended watch in
      pairing mode, and tap **Scan**. Select the correct device, then use **Set up
      watch**. Check the participant-to-watch assignment before proceeding to the
      next participant. See :doc:`Garmin Integration <Garmin_Integration>` for
      supported devices and pairing details.

**Synchronize and check uploads**

Use **Sync** on the participant's card to retrieve watch data. Check both
stages of the transfer: **Watch → phone** and **Phone → server**. The summary
shows received files and uploaded records; a connected watch alone does not
confirm that its data has reached the server. Use **Pending upload** to find
transfers that still need attention and
:ref:`JDash Compliance Monitoring <jdash-compliance-monitoring>` for server-side
follow-up.

.. container:: screens

   .. image:: image/Social/AndroidClinicAdded.png
      :width: 260px

   .. image:: image/Social/AndroidClinicViewPopulated.png
      :width: 260px


.. _social-admin-tools-android:

Administrator Tools
-------------------

.. container:: screen-text

   .. only:: language_de

      .. image:: image/DE/Social/Android/administrator/SocialAndroidAdmintools.jpg
         :width: 260px

   .. container:: screen-text-body

      Open **Administrator settings** from the Android main menu. The administrator code is provided to study investigators on request from :ref:`our team <contact-us>`. The tools include **General**, **Garmin** when configured for the study, and **Data Overview**. Some controls retain English labels even when the app language is German.

Under **General**, review the app mode, participant number, recording frequency, app language, network preference, Bluetooth-beacon options, and available services. Change these settings only as directed by the study team. The screenshots illustrate available controls; their switch positions are examples rather than recommended settings.

.. only:: language_de

   .. raw:: html

      <div style="display:flex;flex-wrap:wrap;gap:20px;justify-content:center;align-items:flex-start;margin:20px 0">
         <img src="_static/DE/Social/Android/administrator/SocialAndroidAdminSettingsDE.jpg" alt="SocialAndroidAdminSettingsDE" style="width:280px;max-width:100%;height:auto;border-radius:12px">
         <img src="_static/DE/Social/Android/administrator/SocialAndroidAdminSettings2DE.jpg" alt="SocialAndroidAdminSettings2DE" style="width:280px;max-width:100%;height:auto;border-radius:12px">
         <img src="_static/DE/Social/Android/administrator/SocialAndroidAdminSettings3DE.jpg" alt="SocialAndroidAdminSettings3DE" style="width:280px;max-width:100%;height:auto;border-radius:12px">
         <img src="_static/DE/Social/Android/administrator/SocialAndroidAdminSettings4DE.jpg" alt="SocialAndroidAdminSettings4DE" style="width:280px;max-width:100%;height:auto;border-radius:12px">
      </div>

Use **Data Overview** to inspect locally recorded phone and Garmin data. Select **All**, **Phone**, **Garmin**, or the non-zero filter, refresh the view, and tap a bar for recent records. Local records do not by themselves confirm a successful upload. For wearable configuration, live values, and diagnostics, see :doc:`Garmin Integration <Garmin_Integration>`.

.. only:: language_de

   .. raw:: html

      <div style="display:flex;flex-wrap:wrap;gap:20px;justify-content:center;align-items:flex-start;margin:20px 0">
         <img src="_static/DE/Social/Android/administrator/SocialAndroidAdminDebugDE.jpg" alt="SocialAndroidAdminDebugDE" style="width:280px;max-width:100%;height:auto;border-radius:12px">
         <img src="_static/DE/Social/Android/garmin/SocialAndroidAdminDebugGarminDE.jpg" alt="SocialAndroidAdminDebugGarminDE" style="width:280px;max-width:100%;height:auto;border-radius:12px">
      </div>


.. _social-troubleshooting-android:

Troubleshooting
---------------

If enrollment or collection is incomplete:

- Check internet connectivity and camera permission, and ask the study team
  to verify the QR code if scanning does not complete enrollment.
- Review the :ref:`Android permissions <social-permissions-android>` and
  background settings if expected sensor data is missing.
- If tasks do not start, ask the study team to check that Active Labeling is
  enabled and the task list has downloaded. Check the requested activity and
  microphone permissions on the phone.
- Follow :doc:`Troubleshooting <Troubleshooting>` before sending a support
  request. Do not uninstall unless the study team asks you to do so.

.. _jtrack-social-ios:

iOS
+++

Install & Join the Study
------------------------


1. Open `JTrack Social in the App Store <https://apps.apple.com/de/app/jtrack-social/id1645319896>`__.

.. container:: screen-cards four

   .. container:: card

      .. image:: _static/Social_iOS_AppStore.png
         :width: 220px
         :alt: JTrack Social listing in the iOS App Store

      2. Install **JTrack Social** on your iPhone.

   .. container:: card

      .. only:: language_de

         .. image:: image/DE/Social/iOS/enrollment/SocialJoinDE.PNG
            :width: 220px
            :alt: JTrack Social welcome screen with the Join study button

      .. image:: _static/Social_iOS_Notify.png
         :width: 220px
         :alt: iOS JTrack Social enrollment screen and notification prompt

      3. Open **JTrack Social** and tap **Join study**.

   .. container:: card

      .. image:: _static/Social_iOS_Camera.png
         :width: 220px
         :alt: iOS camera permission prompt for study QR-code scanning

      4. Allow **Camera** access when prompted so the app can scan your study QR code.

   .. container:: card

      .. image:: _static/Social_iOS_Enrolled.png
         :width: 220px
         :alt: iOS Enrollment successful confirmation with the Okay button

      5. Scan the **QR code** provided by your study team.

6. Complete the :ref:`iOS permissions <social-permissions-ios>` requested
   for your study, then check the enrollment result below.

.. container:: screen-text

   .. only:: language_de

      .. image:: image/DE/Social/iOS/enrollment/SocialEnrollByInputDE.PNG
         :width: 260px
         :alt: Manual enrollment with complete SubjectID including its suffix and the Sign in button

   .. container:: screen-text-body

      .. tip::

         **Enroll without scanning a QR code:** press and hold the enrollment
         button (**Join study** / **Enroll to study**) for several seconds to open
         manual entry. Enter the **complete SubjectID** provided by your study team,
         including the activation suffix such as ``_1``, ``_2``, ``_3``, or ``_4``.
         The app identifies the study automatically. Tap **Sign in** to submit it.
         Use the supplied identifier exactly; do not omit or invent the suffix.

Check Enrollment
~~~~~~~~~~~~~~~~

After successful enrollment by QR code or manual entry, the app displays
**Enrollment successful**. Tap **Okay** and complete any remaining study permission prompts.
If this message does not appear, check your internet connection. For QR-code
enrollment, also check camera permission and the supplied code. For manual
entry, ask the study team to verify the complete SubjectID and suffix.

Enrollment and data transfer are separate checks. Follow
:ref:`background collection guidance <compliance-social>` and ask the study
team to check received data in :ref:`JDash Compliance Monitoring
<jdash-compliance-monitoring>` if collection appears incomplete.

.. _social-study-info-ios:

Study Menu and Information
~~~~~~~~~~~~~~~~~~~~~~~~~~

The main screen shows **Record activity** when Active Labeling is enabled.
If a Garmin device is paired, its card shows one status, such as **Everything
OK** or **Not reachable**, its battery level, when data last came from the
device, and whether it has been sent. Use **Check fit** or **Try again** on the card as described in
:ref:`Device Status on the Main Screen <garmin-device-card>`. Open the menu using the
three-dot button. A setup reminder can identify an incomplete component such
as the Bluetooth beacon; dismissing the reminder does not complete that setup.

.. container:: screens

   .. image:: image/Social/iOS/garmin/SocialMainGarminOKEN.jpg
      :width: 260px
      :alt: Main screen with a Garmin device card showing Everything OK and the Record activity button

   .. image:: image/Social/iOS/overview/SocialMainIncompleteEN.jpg
      :width: 260px
      :alt: Main screen with incomplete Bluetooth beacon setup and reminder choices

.. container:: screen-text

   .. image:: _static/SocialMenuEN.jpg
      :width: 260px
      :alt: iOS study menu with participant ID, enrollment date, study progress, Garmin, and active sensor data

   .. container:: screen-text-body

      Open the main menu to check the **Subject ID**, enrollment date, current study
      day, and remaining days. **App language** changes the app language independently
      of this documentation. **Info** shows the installed app version and the sensors
      enabled for the current study. Tap a sensor entry for its explanation; technical
      wearable names such as ``HEART_RATE`` may remain in English.

.. container:: screens

   .. image:: image/Social/iOS/overview/SocialInfoEN.jpg
      :width: 200px
      :alt: Info view with app version and study-specific recording information

   .. image:: image/Social/iOS/overview/SocialInfoSensorsEN.jpg
      :width: 200px
      :alt: Enabled smartphone sensors with links to their explanations

   .. image:: image/Social/iOS/overview/SocialInfoWearablesEN.jpg
      :width: 200px
      :alt: Enabled wearable sensors shown by their technical names

   .. image:: image/Social/iOS/overview/SocialInfoScalesEN.jpg
      :width: 200px
      :alt: Enabled scale sensors shown by their technical names

Bluetooth Beacon (When Configured)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

If the study uses a **Bluetooth beacon**, open its entry in the main menu.
Select the model supplied by the study team, place the beacon next to the
phone, and tap **Search beacon**. Select only your study beacon: other nearby
Bluetooth devices may also be listed. Keep the study beacon at home and leave
Bluetooth enabled, as instructed by the study team.

.. container:: screen-cards

   .. container:: card

      .. image:: image/Social/iOS/overview/SocialBeaconEN.jpg
         :width: 260px
         :alt: Bluetooth beacon setup with model selection, Search beacon, troubleshooting help, and reminder control

      If the beacon is not found, use the on-screen help. For the illustrated
      Accent Systems iBKS105, the app suggests removing and reinserting the battery
      before searching again. Follow the instructions for your supplied model.
      **Remind me later** and **Do not remind again** control reminders; neither
      confirms that setup or reception succeeded.

   .. container:: card

      .. image:: image/Social/iOS/overview/SocialBeaconConnectedEN.jpg
         :width: 260px
         :alt: Connected Bluetooth beacon with paired beacon name, Last seen timestamp, and Remove beacon

      The app records the beacon connection state approximately every **15 minutes**
      when iOS permits execution. Missed observations remain gaps. A saved pairing
      or a **Waiting for Bluetooth beacon** message alone does not establish recent
      reception; check the **Last seen** timestamp when available.

.. _social-permissions-ios:

Permissions
-----------

Allow the permissions requested for the sensors enabled in your
:ref:`study configuration <jdash-studies>`. Follow only the prompts relevant
to your study. The :ref:`Application Permissions <application-permissions>`
reference explains each permission's purpose.

.. _social-permission-check-ios:

Permission Check
~~~~~~~~~~~~~~~~

.. container:: screen-cards

   .. container:: card

      .. image:: image/Social/PermissionCheck.png
         :width: 280px
         :alt: Checking for expected Permissions and pointing to iOS Settings if anything is missing

      Open the main menu and choose **Check Permissions** to review the permissions
      expected for your study. If a required permission is missing, follow the app's
      instructions to open iOS Settings and grant it, then return and check again.
      This checks authorization; use the :ref:`debugger <social-debugging-ios>` to
      check whether sensor data is actually available.

   .. container:: card

      .. image:: image/Social/SocialPermissionCheckResult.jpg
         :width: 280px
         :alt: Permission Check result showing All permissions granted and Microphone not yet requested

      The result distinguishes granted permissions from those **not yet requested**.
      For example, **All permissions granted** can appear alongside **Not yet
      requested: Microphone**. This does not mean microphone access was denied or
      that every possible sensor has been authorized; interpret it against the
      study's requested sensors.


Activity and Bluetooth
~~~~~~~~~~~~~~~~~~~~~~~

Allow the requested motion/activity access for activity measurements. If your
study uses a wearable or Bluetooth beacon, allow Bluetooth access so the phone
can communicate with the configured device. This permission is separate from
the SensorKit research-data authorization.

.. container:: screens

   .. image:: _static/Social_iOS_Activity.png
      :width: 240px
      :alt: iOS motion and fitness permission prompt for JTrack Social

   .. image:: _static/Social_iOS_Bluetooth.png
      :width: 240px
      :alt: iOS Bluetooth permission prompt for connecting to wearable devices


Location Access (When Configured)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

If location recording is enabled for the study, choose **Allow While Using
App** in the first location prompt. For collection outside the foreground,
follow the later prompt to change access to **Always Allow**, or use the app's
permission-check guidance to review the setting. Foreground-only access does
not grant background location access.

The prompt explains that location is stored relative to an origin and that
longitude is randomly shifted on the device. Interpret movement relative to
that origin rather than treating shifted coordinates as a real map position.

.. only:: language_de

   .. container:: screens

      .. image:: image/DE/Social/iOS/permissions/SocialPermissionLocationDE.PNG
         :width: 240px
         :alt: Initial location permission request with Allow While Using App

      .. image:: image/DE/Social/iOS/permissions/SocialPermissionLocationPermDE.PNG
         :width: 240px
         :alt: Follow-up location request offering a change to Always Allow


SensorKit Authorization
~~~~~~~~~~~~~~~~~~~~~~~~

.. note::

   **For study investigators:** publications using SensorKit data should
   acknowledge Apple SensorKit. See :ref:`Acknowledging SensorKit in Publications
   <sensorkit-publications>` for suggested wording and agreement checks.

If the study requests SensorKit access, complete the research-data request:

.. container:: screen-cards

   .. container:: card

      .. image:: _static/Social_iOS_Sensorkit1.png
         :width: 220px
         :alt: Research Sensor and Usage Data Request with the Review Request button

      1. Read **Research Sensor & Usage Data Request**, including the research
         purpose, and tap **Review Request**.

   .. container:: card

      .. image:: _static/Social_iOS_Sensorkit2.png
         :width: 220px
         :alt: Research-data category authorization with Allow Collection and Sharing

      2. Review each requested data category and its explanation. Tap
         **Allow Collection & Sharing** to authorize the category for the study.

   .. container:: card

      .. image:: _static/Social_iOS_Sensorkit3.png
         :width: 220px
         :alt: Authorisation Review listing granted research-data categories and the Done button

      3. On **Authorisation Review**, check the categories listed as authorized,
         then tap **Done**. The German example lists device usage, phone usage,
         and wrist detection; the categories shown depend on the study.

.. note::

   The requested categories and wording depend on the study and iOS version.
   Follow the prompts on your device. If you cancel or deny a permission,
   tell the study team so they can help check the required setup. Android's
   Usage access and battery-optimization settings do not apply to iOS.

.. _social-status-mobile-data:

Status Reports via Mobile Data
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. container:: screen-text

   .. image:: image/Social/SocialStatusCellular.jpg
      :width: 300px
      :alt: Mobile-data choice for technical status reports, separate from measurement uploads

   .. container:: screen-text-body

      JTrack Social sends :ref:`technical status reports
      <social-weekly-status-report>` to help the study team check enabled sensors,
      permissions, and pending data. If the phone rarely connects to Wi-Fi, you can
      choose **Allow status reports only** in the mobile-data prompt so these reports
      can still be sent. Choose **Wi-Fi only** to keep reports on Wi-Fi. Older app
      versions label these choices **Enable** and **Cancel**.

The current app describes status reports as **less than 1 MB per report**,
with regular reports every **three days**. Older versions of the prompt may
still refer to the previous weekly schedule. These
reports are linked to the Subject ID and include technical status, study and
device identifiers, and a notification token when available. They contain no
sensor measurements or recordings. This choice does **not** authorize
measurement uploads over mobile data. You can review the choice under
**Administration → General → Status reports via mobile data**
(labelled **Weekly status via mobile data** in older versions).

For the report contents and sending schedule, see
:ref:`Technical Status Report <social-weekly-status-report>`.

.. _active-labeling-ios:

Active Labeling
---------------

On iOS, Active Labeling is available from the main view when enabled in the
:ref:`study configuration <active-tracking>`. The shared
:ref:`Active Labeling overview <social-active-labeling>` describes the recorded
data and upload behavior.

Participant Flow
~~~~~~~~~~~~~~~~

Participants can:

1. Select a predefined task using autocomplete or enter one manually.
2. Review the task instructions.
3. Adjust the duration if needed.
4. Start the task.
5. Wait through the short countdown before data recording begins.
6. Perform the task while the selected sensors run in the background.
7. Let the task stop automatically or stop it manually.


.. container:: screens

   .. image:: image/Social/iOS/active-labeling/SocialActiveLabelingSelectEN.jpg
      :width: 260px
      :alt: Active Labeling with a selected task, its instructions, the duration, and the start button

   .. image:: image/Social/iOS/active-labeling/SocialActiveLabelingPrepareEN.jpg
      :width: 260px
      :alt: Preparation countdown before recording starts automatically

The app logs:

- Task name
- Timestamp
- Duration
- Sensor data during the session

.. _social-data-collection-ios:

Data collection and transfer on iOS
------------------------------------

JTrack Social distinguishes between collecting measurements, storing them on
the phone, and sending them to the study server. Data can therefore be present
on the phone even when no recent upload is visible on the server. Collection
depends on the study configuration, the required permissions, the availability
of the data source, and the execution time provided by iOS.

Passive collection and automatic uploads
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Passive sensors collect or retrieve data without starting an active-labeling
session. Only sensors enabled for the study are used. Depending on the sensor,
data arrive through callbacks or are fetched during foreground or background
execution. Wearable synchronization is a separate step: retrieving data from
a Garmin device onto the phone does not itself upload those data to the server.

The upload policy distinguishes between high-frequency measurements and other
passive data:

* High-frequency streams configured in Hz use batches of up to **2,500 data
  points**. A final batch can contain fewer points when pending data are drained,
  for example during an explicit upload.
* Other passive streams become eligible for automatic upload when **1,000 data
  points** are pending, or when no successful upload for that stream has occurred
  on the current local calendar day, whichever condition is met first.
  Upload requests contain up to **1,000 data points**, with a smaller final batch
  if necessary.
* A stream with no previous successful upload can send a smaller initial batch.
  Empty streams do not generate measurement uploads.

The daily check is an upload-scheduling rule, not a requirement that each file
contains exactly one day's measurements. A backlog may span several measurement
days and require multiple requests. Eligibility is evaluated separately for
the relevant sensor or wearable stream; a low-volume stream should not have to
wait for another stream to accumulate enough measurements.

.. important::

   Automatic uploads are attempted when the app has an execution opportunity
   and an allowed network connection. iOS controls background execution, so
   JTrack cannot guarantee an upload every day or at a fixed time. An unavailable
   network, an unreachable server, or insufficient background execution time
   can postpone sending. Pending data remain available for a later attempt.

Manual synchronization can send pending data without waiting for the normal
automatic-upload threshold. Upload batch sizes describe the number of stored
records, not the sampling frequency, file size, or duration of the recording.
Audio recordings are handled as recording files rather than batches of numeric
sensor points.

Before a manual synchronization sends a voice recording larger than 50 MB, the
app shows **Large voice recording** with its size. Sending it can take several
minutes and uses a lot of data. Choose **Send now** while on Wi-Fi and keep the
app open, or choose **Later**.

Active labeling and delayed SensorKit data
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Active labeling associates measurements with a defined task, time interval,
study, and subject. Only the active sensors configured for that study are used.
Direct recordings can already be stored locally before supplementary SensorKit
data become available.

For enabled accelerometer and gyroscope streams, SensorKit can supplement the
direct recordings. The Active Sensor Data view provides the session-specific
fetch workflow, normally **48 to 167 hours after the task ends**. This is the
app's fetch window, not a guarantee that SensorKit has recorded or will return
data for every session. Fetching SensorKit data and sending data to the study
server are separate operations.

When a participant leaves the study, the confirmation warns if active-labeling
recordings from the last two days cannot be sent yet, because the phone releases
their motion data only after about 48 hours. Leaving now loses these recordings.
To keep them, leave the study two days later; **Leave anyway** leaves at once.
If a large voice recording is waiting, the confirmation also notes that it is
sent first, which can take several minutes on Wi-Fi with the app open.

The session controls have distinct purposes:

* **Load SensorKit data** retrieves available supplementary data for the session.
  Repeated fetches merge new samples without intentionally duplicating samples
  already retained or acknowledged as sent. A cooldown can temporarily disable
  another fetch.
* **Send and delete** uploads the session's pending data and removes the
  successfully transferred local measurement data. A loading indicator remains
  visible while this operation is running. A failed operation must not be
  interpreted as a completed transfer.
* **Wrap data collection** moves the session to the finished section. It does
  not itself send or delete measurements. Reopening is time-limited; in Shared
  Phone Mode it also requires that the subject has not left.

In ordinary single-subject operation, enabled upload paths can transfer pending
recordings automatically. Shared Phone Mode deliberately differs: active
recordings are retained for local review and are not automatically uploaded.
The conductor explicitly sends an individual session or uses the Shared Phone
Dashboard to send all pending data. Measurements are separated by subject and
sensor when preparing uploads, even when several subjects use the same phone.

In Shared Phone Mode, local quality-control plots can display direct and
SensorKit measurements together. These plots support review but do not certify
complete data coverage. Participant-facing operation does not expose these
quality-control plots as behavioral feedback.

Network access and local retention
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Measurement uploads normally require **Wi-Fi**. Administrators can separately
allow mobile data for regular data sending and for leaving a study with its
final upload. Permission to send technical status reports over mobile data does
**not** authorize measurement uploads over mobile data.

Records are removed from the pending upload queue only after a successful
server response. If sending fails, unacknowledged data remain pending. A lost
server response can still cause a retry of a request already received by the
server; this is not an exactly-once delivery guarantee.

Some data have additional local-history requirements. Garmin sleep and
homeBeacon history are retained locally for administrative review, with sent
state used to exclude acknowledged records from subsequent pending uploads.
Shared active-session records and their subject attribution support delayed
SensorKit retrieval across subject switches. Local retention and cleanup
therefore depend on the data type and workflow, rather than every successful
upload deleting every local record.

.. _social-study-end-ios:

Study End and Final SensorKit Retrieval
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. container:: screen-text

   .. only:: language_de

      .. image:: image/DE/Social/iOS/permissions/SocialSensorKitWrapUp.jpg
         :width: 260px
         :alt: Recording finished screen waiting for final SensorKit data with a connected Garmin card

   .. container:: screen-text-body

      When the configured study duration ends, new recordings stop. The main screen
      can show **Recording finished — waiting for final SensorKit data** while delayed
      SensorKit batches become available, for up to **48 hours**. Keep the app installed
      and allow network access for final processing and uploads. This waiting state
      is different from an active-labeling session's 48–167-hour fetch window and does
      not itself confirm that all data have reached the server.

.. _social-weekly-status-report:

Technical Status Report
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. container:: screen-text

   .. image:: image/Social/SocialStatusCellular.jpg
      :width: 300px
      :alt: Mobile Data consent prompt for technical status reports, separate from measurement uploads

   .. container:: screen-text-body

      In addition to measurements, the app sends a technical status report using the
      ``update_user`` endpoint. A report becomes due when no successful report has
      been sent yet or when three days have elapsed since the previous successful
      report. A changed push-notification token or an explicit status update can
      trigger an earlier report. A failed report does not advance its successful-send
      timestamp.

The report includes:

* ``sensorStates``: the effective sensor configuration reported by the app.
* ``pendingData``: pending-data counts for the relevant enabled sensors and
  wearable streams. These describe unsent data, not all historical data retained
  on the phone. An unavailable count must not be interpreted as zero.
* ``permissionStates``: ``permissionGranted``, ``permissionUnknown``, and
  ``permissionsCheckedAt`` (Unix milliseconds). These are read-only permission
  checks; creating a report does not request new system permissions.
* ``connectedWifi``: whether the phone was using Wi-Fi when the report was
  created. This is not a server-reachability test or a network-usage history.
* Study, subject and device identifiers, app version, device model, shared-admin
  status, and the notification token when available.

.. note::

   The report contains no sensor measurements or audio recordings. However,
   it contains identifiers and is linked to study participation: it is **not
   anonymous**. It is intended to support study operation and technical support.

An enabled sensor is not necessarily authorized or delivering data. Likewise,
absence from ``permissionGranted`` does not by itself establish that a person
explicitly denied permission. Some permissions may not have been requested;
others cannot be determined through a read-only iOS API. In particular,
HealthKit does not expose the user's read-authorization decisions.

The mobile-data question for status reports is presented only after enrollment
and after the app's sensor-permission sequence has finished. Already-enrolled
users who have not made this choice can receive it during a later foreground
visit. Without this consent, status reports wait for Wi-Fi. Granting it permits
only the technical report to use mobile data; it does not enable sensor uploads.

The current settings screen states that each status report uses **less than
1 MB** and that regular reports are sent **every three days**. Older screenshots
may still show the previous weekly wording. This estimate covers status reports,
not measurement uploads or all application network traffic.

Shared Phone Mode sends status reports separately for enrolled profiles,
including the shared administrator. Configuration and pending-data counts are
associated with the respective subject; system permissions describe the shared
phone. Each profile has its own report receipt. If background execution ends
before every due profile has been processed, remaining reports stay due for a
later opportunity.


.. _social-admin-tools:

Administrator Tools
-------------------

Open **Administration** from the iOS app menu to access the protected tools
used by study staff. Use them to check device settings, investigate missing
recordings, and report the phone's sensor state to the server.

.. note::

   The administrator access code is provided to study investigators on request.
   Contact :ref:`our team <contact-us>` to request it.

.. container:: screen-text

   .. image:: image/Social/SocialAdminMenu.jpg
      :width: 300px
      :alt: iOS Admin Tools menu with General, Debugging, and Send sensor states

   .. container:: screen-text-body

      - **Help & documentation:** open the documentation from the Admin Tools menu.
      - **General:** inspect the enrolled user and device, recording frequency,
        upload settings, and enabled sensor services.
      - **Debugging:** inspect live hardware readings or available historical sensor
        data and plots. Historical checks can cover the last 72 hours; the app
        reports when a sensor or its data is unavailable.
      - **Send sensor states:** report the effective local sensor enabled/disabled
        flags to the server. This normally uses Wi-Fi; an administrator can approve
        a one-time cellular exception.
      - **Garmin (optional):** when Garmin is configured for the study, use its
        dashboard for pairing, synchronization, local data, upload status, and
        diagnostic logs. See :doc:`Garmin Integration <Garmin_Integration>`.

.. note::

   The older English screenshot omits Garmin because its example study does
   not configure Garmin sensors. The new German screenshot shows **Garmin Debug**
   for a study with Garmin enabled. This entry is study-dependent.

.. _social-general-settings-ios:

General Settings
~~~~~~~~~~~~~~~~

.. container:: screen-cards

   .. container:: card

      .. image:: image/Social/SocialAdminSettings.jpg
         :width: 280px
         :alt: General settings showing user and device IDs, recording frequency, Advanced Notifications, and separate mobile-data toggles

      Use **UserID** and **DeviceID** to check which enrollment and phone you are
      investigating. Compare the **Recording frequency** with the
      :ref:`study's Active Tracking configuration <active-tracking>`; the displayed
      50 Hz is an example, not a recommended rate for every study.

      **Advanced Notifications** helps you observe when the app saves and sends
      data. See the :ref:`on-device troubleshooting phases <social-troubleshooting-ios>`
      for how to use it during an investigation.

   .. container:: card

      .. image:: image/Social/iOS/administrator/SocialAdminSettingsMobileDataEN.jpg
         :width: 280px
         :alt: Mobile-data settings with separate status-report, measurement-upload, and study-leave permissions

      Under **Mobile Data**, the controls have separate purposes:

      - **Status reports via mobile data** (previously **Weekly status via mobile data**): permits only
        :ref:`technical status reports <social-weekly-status-report>` to use cellular
        data. It does not enable measurement uploads.
      - **Data sending:** permits routine measurement uploads over cellular data.
      - **Leave + final Send:** permits cellular use when leaving the study,
        including final uploads.

These permissions are off by default until enabled; firmware downloads remain
Wi-Fi-only. The screenshots illustrate mobile-data status reporting enabled while
the two measurement-upload permissions remain off.

.. container:: screen-text

   .. image:: image/Social/SocialAdminSettingsSensor.PNG
      :width: 280px
      :alt: General sensor settings with passive service toggles and Active Labeling sensors, with study-dependent switch states

   .. container:: screen-text-body

      **Available services** shows the local sensor toggles, while **Active Labeling**
      groups sensors used during timed tasks. The screenshots illustrate different
      study configurations; do not copy their switch positions into another study. These settings should be checked against the intended
      :ref:`study configuration <jdash-studies>`; enabling a service does not replace
      the required :ref:`iOS permissions <social-permissions-ios>`.

.. _social-debugging-ios:

Debugging
~~~~~~~~~

.. container:: screen-cards

   .. container:: card

      .. image:: image/Social/iOS/administrator/SocialAdminDebugEN.jpg
         :width: 260px
         :alt: Sensor debugger selection menu

      Open **Administration → Debugging** and select a sensor to inspect its current
      readings and available historical data from the past **72 hours**. Use the
      plots to distinguish a sensor that is collecting now from one that recorded
      earlier but has since stopped. The debugger reports unavailable sensors or
      missing historical data. Compare the result with the expected
      :ref:`study configuration <jdash-studies>` and
      :ref:`permissions <social-permission-check-ios>`.

   .. container:: card

      .. image:: image/Social/iOS/administrator/SocialAdminDebugActivityEN.jpg
         :width: 260px
         :alt: Activity history over 72 hours with categorical confidence levels

      The activity example plots changes from the previous 72 hours. Its confidence
      values **33**, **66**, and **100** are categories (low, medium, high), not
      probabilities. The displayed count is an example, not an expected study target.

.. _social-forensic-logging-ios:

Forensic Logging
~~~~~~~~~~~~~~~~

.. container:: screen-text

   .. image:: image/Social/SocialAdminForensic.jpg
      :width: 300px
      :alt: Advanced settings with Forensic logging, Copy forensic log, Diagnostic notifications, and Prepare complete log export

   .. container:: screen-text-body

      Under **Administration → General → Advanced**, enable **Forensic logging**
      and relaunch the app to capture a complete startup. In the same **Advanced**
      section, **Prepare complete log export** prepares the recorded diagnostics
      for export. **Copy forensic log** is also available
      for copying log text. Follow the
      :ref:`troubleshooting workflow <social-troubleshooting-ios>` below when
      collecting a day of diagnostics for the team.

      Logs remain local and are not uploaded automatically. Disabling logging stops
      new entries but retains existing logs. Developer Mode is not required.

Newer versions also offer **Test background connection**, which sends a random
session ID to the server. This is separate from preparing a local log export.
Use it only for a coordinated technical investigation. **Delete diagnostic logs**
removes local logs; prepare any logs needed by the team before using it.

.. warning::

   Administration and debugging controls are intended for trained study staff.
   Changing sensor or recording settings can affect participant data collection;
   keep them consistent with the study protocol.

.. _social-shared-mode:

Shared Phone Mode
~~~~~~~~~~~~~~~~~

For active-labeling-only workflows where several participants use one iPhone,
enable **Shared Phone Mode** under **General**. Synchronize before enabling or
disabling this mode. Unsent recordings retain their original subject when
switching, and the original subject remains the administration profile.

.. image:: image/Social/SocialAdminShared.jpg
   :width: 400px
   :align: center
   :alt: Shared Phone Mode toggle with instructions about synchronization and retaining the original administration profile

**Check and switch the active participant**

.. container:: screen-cards

   .. container:: card

      .. image:: image/Social/SharedModeMainEN.png
         :width: 260px
         :alt: Main screen showing Record activity and the current participant under Logged in as

      Check **Logged in as** on the main screen before recording a task. This
      identifies the participant currently selected on the shared phone.

   .. container:: card

      .. image:: image/Social/SharedModeMenuEN.png
         :width: 260px
         :alt: App menu with Manual Synchronization, Shared Phone Dashboard, Active sensor data, and Administration

      Open the app menu and choose **Shared Phone Dashboard** to manage the phone's
      participants. **Active sensor data** opens the recorded-session view described
      below. **Manual Synchronization** is also available from this menu.

The dashboard identifies the **Administration profile** and the **Active
subject**, with session counts, pending synchronizations, unsent data points, and the
remaining study duration where shown. Use **Switch to** on the intended participant's
card, then recheck **Logged in as** before recording. **Create Label** provides
access to task creation for that participant.

.. container:: screens

   .. image:: image/Social/SharedModeSubjectsEN.jpg
      :width: 260px
      :alt: Shared Phone Dashboard with administration and active-subject cards, pending-session information, Create Label, and Switch to controls

   .. only:: language_de

      .. image:: image/DE/Social/iOS/shared-mode/SocialSharedUser.PNG
         :width: 260px

.. _social-active-session-data:

Active Sensor Data and Quality Control
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use **Active sensor data** from the app menu to review sessions by participant,
task, and recording time. SensorKit supplements direct recordings and, as
shown in this view, can be fetched **48–167 hours after a task ends**. Check
the countdown or **Fetch before** deadline for the individual session.

.. container:: screen-cards

   .. container:: card

      .. image:: image/Social/SharedModeActiveWaitingEN.png
         :width: 260px
         :alt: Active sensor data sessions in Waiting state with countdowns until SensorKit data can be fetched

      - **Waiting:** the SensorKit fetch window has not opened yet. The disabled
        fetch control shows the remaining wait; direct recordings can still be
        inspected with **Quality Control**.

   .. container:: card

      .. image:: image/Social/SharedModeActiveAvailableEN.png
         :width: 260px
         :alt: Session ready to fetch SensorKit data with a fetch deadline, Quality Control, and session-management actions

      - **Ready to fetch:** use **Load SensorKit data** while the session is within
        its fetch window, then inspect the available data.

.. container:: screen-text

   .. image:: image/Social/SharedModeActivePlotsEN.png
      :width: 280px
      :alt: Session Quality Control showing accelerometer and gyroscope sample counts, Core Motion and SensorKit totals, recording gaps, and plots

   .. container:: screen-text-body

      Choose **Quality Control** to inspect sample counts, the split between Core
      Motion and SensorKit samples, the largest recording gaps, and sensor plots.
      Use these details to investigate recording completeness before sending the
      session. A SensorKit count of zero should be interpreted together with the
      session's fetch status; it does not imply that direct Core Motion recording
      failed.

**Session actions**

- **Send and delete session data** combines sending the session data with
  deleting it locally. Use it when the session is ready for transfer.
- **Wrap data collection** ends collection for that session without sending
  or deleting its data.
- **Delete session** is a deletion action, not a synchronization step; use it
  only when the session should be discarded under the study protocol.

For server-side follow-up, check :ref:`JDash Compliance Monitoring
<jdash-compliance-monitoring>`. Local session plots and server receipt provide
complementary checks.

.. _social-troubleshooting-ios:

Troubleshooting
---------------

For incomplete enrollment, first check the QR code or manually entered
Subject ID, internet connection, and camera permission if scanning. For
missing sensor data or uncertain background collection, work through these
on-device checks in order. Protected administration tools should be used
by study staff.

1. Check Permissions
~~~~~~~~~~~~~~~~~~~~

Open **Check Permissions** in the main menu and resolve any missing study
permissions. Recheck after returning from iOS Settings. See
:ref:`Permission Check <social-permission-check-ios>` for the menu screenshot
and instructions.

2. Inspect Current and Historical Data
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use **Administration → Debugging** to check whether each expected sensor is
collecting data now and whether it has recorded data during the previous
**72 hours**. Inspect both live readings and historical plots; a permission
being granted does not by itself confirm that recordings exist. See
:ref:`Debugging <social-debugging-ios>`.

3. Observe Save and Send Notifications
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Enable **Advanced Notifications** in
:ref:`General settings <social-general-settings-ios>` to get a feel for when
data is saved and sent during normal phone use. Note the times when expected
activity is missing, and compare them with the debugger and
:ref:`JDash received-data checks <jdash-compliance-monitoring>`.

Disable the extra notifications after the investigation. Notifications can
influence phone use and the experiment, so repeat checks with them disabled
when comparing behavior.

4. Record a Day of Forensic Logs and Export
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

If the preceding checks do not explain the problem:

1. Enable :ref:`Forensic logging <social-forensic-logging-ios>` under
   **Administration → General → Advanced**, then relaunch the app.
2. Leave logging enabled for about **one day** while using the phone normally.
   Note the times of any missing recordings or failed sends.
3. Return to **Administration → General → Advanced** and tap
   **Prepare complete log export**.
   Export the prepared log and send it to :ref:`our team <contact-us>` with
   the study ID, device/app versions, and the times and symptoms observed.
   The :doc:`support reporting guide <Troubleshooting>` lists the details
   to include.
4. Disable forensic logging when the investigation is complete.

.. image:: image/Social/SocialAdminForensic.jpg
   :width: 400px
   :align: center
   :alt: Forensics screen with local logging controls and Prepare complete log export

The export is prepared locally; it is not sent to the team automatically.
The separate **Diagnostic notifications** toggle shown on this screen can
also affect the experiment. Repeat observations with notifications disabled
when assessing normal background behavior.

For background settings, see
:ref:`Compliance Optimization for JTrack Social <compliance-social>`.
If an Active Labeling task will not start, also ask the study team to check
that it is enabled in the :ref:`study configuration <active-tracking>` and
that the task list has downloaded.

Technical Notes
+++++++++++++++

Platform Implementation
-----------------------

The Android and iOS apps use the same study enrollment, sensor configuration, active-labeling, local-storage, and server-upload concepts. Platform APIs differ, but the participant workflow and resulting JTrack data model are kept as comparable as possible.

On iOS, JTrack Social currently:

* records only the phone sensors enabled by the downloaded :ref:`study configuration <jdash-studies>`;
* uses Core Motion for activity, pedometer, and active-labeling motion data;
* uses SensorKit for supported historical data such as app usage and lock/unlock information;
* supports location, Apple Health, audio during configured active-labeling tasks, and Garmin wearables when enabled;
* stores data locally until it can be uploaded securely; and
* stops new recording when the configured :ref:`study duration <jdash-studies>` ends, while allowing delayed SensorKit batches to be retrieved for up to 48 hours.

As on Android, not every module is available or enabled in every study. iOS permissions and background scheduling are controlled by the operating system and may therefore differ slightly from Android.

Active Labeling Records
-----------------------

Each Active Labeling session results in:

- A ``labeling event`` with ``taskname``, ``startTimestamp``, ``endTimestamp``, and ``duration``
- Sensor data, such as accelerometer and gyroscope samples, tagged with the task name
- An optional audio file that can be zipped and uploaded
- A corresponding database entry such as ``ActiveLabelingSensor``, ``ActiveLabelingSession``, or ``ActiveLabelingTasks``

.. important::
   The task name is included as a label in every recorded sensor sample. This supports supervised learning and later analysis.

Upload Conditions
-----------------


After the task finishes:

- Sensor data is saved locally.
- If the device is online and the server is reachable, the data is uploaded to the study backend.
- If audio recording is enabled, the audio file is zipped and transmitted as part of the upload.
- After successful upload, local files are deleted to save space.

.. note::
   Data is only uploaded if ``JTrack_serverOnline`` and ``JTrack_connected`` are both ``true``.

.. _sensor-comparison:

Sensor Data in Comparison between Android & iOS
+++++++++++++++++++++++++++++++++++++++++++++++

The overview above explains the sensor modules in plain language. The comparison below is intended for more technical readers who need platform-specific units, resolutions, and implementation details.

Example server records and export concepts are documented under :doc:`Data Storage <developers>`.

.. list-table:: Platform comparison
   :header-rows: 1
   :widths: 14 17 17 18 18 28

   * - Sensor
     - Unit (iOS)
     - Unit (Android)
     - Resolution (iOS)
     - Resolution (Android)
     - Notes
   * - Accelerometer
     - ``x, y, z`` in m/s²
     - ``x, y, z`` in m/s²
     - Up to 100 Hz
     - Up to 100 Hz
     - Active Labeling only; high sampling rates increase battery use and data volume.
   * - Gyroscope
     - ``x, y, z`` rotation rate
     - ``x, y, z`` rotation rate
     - Up to 100 Hz
     - Up to 100 Hz
     - Active Labeling only; records rotation and orientation changes.
   * - Activity recognition
     - Numeric activity code
     - Numeric activity code
     - On state changes, with iOS-side filtering
     - On state changes, as provided by Android
     - Platform support for individual activity states differs.
   * - Application usage
     - Foreground duration in seconds
     - Foreground duration in milliseconds
     - SensorKit intervals, typically 15 minutes
     - Dynamic intervals beginning at midnight
     - iOS may provide categories for third-party apps; Android provides app names and categories.
   * - Lock/unlock
     - Counts and time in each state
     - Individual lock or unlock events
     - SensorKit intervals, typically 15 minutes
     - Live events
     - The resulting records differ because the operating systems expose different APIs.
   * - Pedometer
     - Steps per interval
     - Steps per interval
     - Dynamic
     - Dynamic
     - Historical availability depends on the operating system and permission state.

Garmin Pairing & Sync
+++++++++++++++++++++

If your :ref:`study uses a Garmin wearable <jdash-studies>`, pairing and syncing are handled directly inside **JTrack Social**.
For participants, the main steps are:

1. Charge the Garmin device and turn it on.
2. Enable **Bluetooth** on your phone.
3. Open the Garmin pairing flow inside **JTrack Social** and follow the on-screen prompts.
4. Wait for the first sync to finish before starting normal study participation.
5. Keep the watch worn, charged, and within Bluetooth range of the phone.

.. tip::
   If syncing seems delayed, first check that Bluetooth is enabled, the watch battery is not low, and JTrack Social is allowed to run in the background on the phone.

Detailed Garmin Guide
---------------------

For full Garmin setup, pairing, dashboard configuration, syncing, and troubleshooting steps, see :doc:`Garmin Integration <Garmin_Integration>`.

