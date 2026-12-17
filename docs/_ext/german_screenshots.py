"""German screenshot overrides, referencing the uploaded DE assets in place."""
from pathlib import Path
import shutil
from docutils import nodes

# Images handled by Sphinx's image collector (source-relative paths).
DIRECTIVES = {
    'image/Social/SharedModeMainEN.png': 'Social/iOS/shared-mode/SocialSharedMainDE.jpg',
    'image/Social/SharedModeMenuEN.png': 'Social/iOS/shared-mode/SocialSharedMenuDE.PNG',
    'image/Social/SharedModeSubjectsEN.jpg': 'Social/iOS/shared-mode/SocialSharedAdmin.PNG',
    'image/Social/SharedModeActiveWaitingEN.png': 'Social/iOS/shared-mode/SocialSharedSessionDE.PNG',
    'image/Social/SharedModeActivePlotsEN.png': 'Social/iOS/shared-mode/SocialSharedQC_DE.PNG',

    'image/EMA/EMA_3.png': 'EMA/Android/setup/EMAAndroidPermCameraDE.jpg',
    'image/Social/active_label_01.png': 'Social/Android/active-labeling/SocialAndroidActiveLabelingDE.jpg',
    'image/Social/active_label_02.png': 'Social/Android/active-labeling/SocialAndroidActiveSelectAddDE.jpg',
    'image/Social/active_label_03.png': 'Social/Android/active-labeling/SocialAndroidActiveSelectDE.jpg',
    'image/Social/active_label_04.png': 'Social/Android/active-labeling/SocialAndroidActiveInstrDE.jpg',
    'image/Social/active_label_05.png': 'Social/Android/active-labeling/SocialAndroidActivePrepDE.jpg',

    'image/Social/social_1.png': 'Social/Android/enrollment/SocialAndroidGooglePlayDE.jpg',
    'image/Social/social_2.png': 'Social/Android/enrollment/SocialAndroidLoginDE.jpg',
    'image/Social/AndroidMainMenu.png': 'Social/Android/overview/SocialAndroidMenuDE.jpg',
    'image/Social/social_6.png': 'Social/Android/permissions/SocialAndroidManageOffDE.jpg',
    'image/Social/social_10.png': 'Social/Android/permissions/SocialAndroidLocationDE.jpg',
    '_static/social_12.png': 'Social/Android/permissions/SocialAndroidActivityDE.jpg',
    'image/EMA/EMA_1.png': 'EMA/Android/setup/EMAAndroidPlayStoreDE.jpg',

    '_static/Social_iOS_Camera.png': 'Social/iOS/permissions/SocialQR_DE.PNG',
    '_static/Social_iOS_Enrolled.png': 'Social/iOS/enrollment/SocialEnrollmentSuccessDE.PNG',
    '_static/Social_iOS_AppStore.png': 'Social/iOS/enrollment/SocialAppStoreDE.jpg',
    '_static/Social_iOS_Notify.png': 'Social/iOS/permissions/SocialPermissionNotiDE.PNG',
    '_static/Social_iOS_Activity.png': 'Social/iOS/permissions/SocialPermissionMotionDE.PNG',
    '_static/Social_iOS_Bluetooth.png': 'Social/iOS/permissions/SocialPermissionBluetoothDE.PNG',
    '_static/Social_iOS_Sensorkit1.png': 'Social/iOS/permissions/SocialSensorKitIntroductionDE.PNG',
    '_static/Social_iOS_Sensorkit2.png': 'Social/iOS/permissions/SocialSensorKitGrantDE.PNG',
    '_static/Social_iOS_Sensorkit3.png': 'Social/iOS/permissions/SocialSensorKitSummaryDE.PNG',
    '_static/GarminFirmwareUpdate.png': 'Social/iOS/garmin/SocialGarminFirmwareDE.PNG',

    'image/JDash/JDashSurveyQuestionAction.png': 'JDash/surveys/JDashSurveyQuestionActionDE.png',
    'image/JDash/dash_data_deletion_form.png': 'JDash/account/JDashDeleteRequestDE.png',
    'image/JDash/JDashRegister.png': 'JDash/account/JDashRegisterDE.png',
    'image/JDash/dash_create_ema.png': 'JDash/studies/JDashStudyCreateEMA_DE.png',
    'image/JDash/JDashStudyStatus.png': 'JDash/studies/JDashStudyStatusDE.png',
    'image/JDash/JDashRemoveSubject.png': 'JDash/studies/JDashStudyViewDelete.png',
    'image/JDash/JDashRemoveSubjectDeleteData.png': 'JDash/studies/JDashStudyViewDeleteConfirm.png',
    'image/JDash/JDashNotification.png': 'JDash/studies/JDashStudyViewNotification.png',
    'image/JDash/JDashConcludeStudy.png': 'JDash/studies/JDashStudyViewConcludeDE.png',
    'image/JDash/JDashSurveyCreate.png': 'JDash/surveys/JDashSurveyCreateDE.png',
    'image/JDash/JDashSurveyCategories.png': 'JDash/surveys/JDashSurveyCategory.png',
    'image/JDash/JDashSurveyQuestionAdvanced.png': 'JDash/surveys/JDashSurveyQuestionAdvancedSettingDE.png',
    'image/JDash/jdash_activate_question2.png': 'JDash/surveys/JDashSurveyConditionalActivateDE.png',
    'image/JDash/jdash_activate_question3.png': 'JDash/surveys/JDashSurveyConditionalDeactivateDE.png',
    'image/JDash/JDashSurveyAnswers.png': 'JDash/surveys/JDashSurveyAnswersDE.png',

    'image/JDash/JDashSurveyQuestionCreate.png': 'JDash/surveys/JDashSurveyQuestionEditDE.png',
    'image/JDash/JDashSurveyEdit.png': 'JDash/surveys/JDashSurveyEditDE.png',
    'image/JDash/JDashSurveyView.png': 'JDash/surveys/JDashSurveyOverviewDE.png',
    'image/JDash/JDashHistory.png': 'JDash/studies/JDashStudyHistoryDE.png',
    'image/JDash/JDashHistoryJSON.png': 'JDash/studies/JDashStudyVersionsDE.png',
    'image/JDash/JDashStudyQC.png': 'JDash/studies/JDashStudyQC_DE.png',
    'image/JDash/JDashStudyView.png': 'JDash/studies/JDashStudyViewDE.png',
    'image/JDash/JDashActiveTasks.png': 'JDash/studies/JDashStudyCreateActiveTasksDE.png',
    'image/JDash/JDashActiveTracking.png': 'JDash/studies/JDashStudyCreateActiveDE.png',
    'image/JDash/JDashPassiveSensors.png': 'JDash/studies/JDashStudyCreatePassiveDE.png',
    'image/JDash/JDashStudyCreate.png': 'JDash/studies/JDashStudyCreateDE.png',
    'image/JDash/JDashStudyGrid.png': 'JDash/studies/JDashStudyGridDE.png',
    'image/JDash/JDashProfileAccess.png': 'JDash/account/JDashProfileStudyAccessDE.png',
    'image/JDash/JDashProfileInfo.png': 'JDash/account/JDashProfileDE.png',
    'image/JDash/JDashLogin.png': 'JDash/account/JDashLoginDE.png',
    'image/Social/PermissionCheck.png': 'Social/iOS/overview/SocialMenu2.jpg',
    'image/Social/SocialPermissionCheckResult.jpg': 'Social/iOS/permissions/SocialPermissionCheck.jpg',
    'image/Social/SocialStatusCellular.jpg': 'Social/iOS/overview/SocialStatusPopupDE.PNG',
    'image/Social/SocialAdminMenu.jpg': 'Social/iOS/administrator/SocialAdmintools.jpg',
    'image/Social/SocialAdminSettings.jpg': 'Social/iOS/administrator/SocialAdminSettings.PNG',
    'image/Social/SocialAdminSettingsSensor.PNG': 'Social/iOS/administrator/SocialAdminSettingsSensoren.jpg',
    'image/Social/SocialAdminForensic.jpg': 'Social/iOS/administrator/SocialAdminSettingsLogging.jpg',
    'image/Social/SocialAdminShared.jpg': 'Social/iOS/administrator/SocialAdminGeteilterModus.PNG',
    '_static/JDash_Garmin.png': 'JDash/studies/JDashWearablesDE.png',
    'image/JDash/JDashWearables.png': 'JDash/studies/JDashStudyCreateWearablesDE.png',

    # iOS Garmin redesign (device card, Add device, admin tools)
    'image/Social/iOS/garmin/SocialMainGarminOKEN.jpg': 'Social/iOS/garmin/SocialMainGarminOKDE.jpg',
    'image/Social/iOS/garmin/GarminCardNotReachableEN.jpg': 'Social/iOS/garmin/GarminCardNotReachableDE.jpg',
    'image/Social/iOS/garmin/GarminAddDeviceEN.jpg': 'Social/iOS/garmin/GarminAddDeviceDE.jpg',
    'image/Social/iOS/garmin/GarminAdminDashboardEN.jpg': 'Social/iOS/garmin/GarminAdminDashboardDE.jpg',
    'image/Social/iOS/garmin/GarminCheckStartEN.jpg': 'Social/iOS/garmin/GarminCheckStartDE.jpg',
    'image/Social/iOS/garmin/GarminCheckStudySetupEN.jpg': 'Social/iOS/garmin/GarminCheckStudySetupDE.jpg',
    'image/Social/iOS/garmin/GarminCheckLiveSensorsEN.jpg': 'Social/iOS/garmin/GarminCheckLiveSensorsDE.jpg',
    'image/Social/iOS/garmin/GarminDataSyncsEN.jpg': 'Social/iOS/garmin/GarminDataSyncsDE.jpg',
    'image/Social/iOS/garmin/GarminAdminSleepEN.jpg': 'Social/iOS/garmin/SocialAdminGarminDebugSleep.jpg',
    **{
        f'image/Social/iOS/garmin/{name}EN.jpg': f'Social/iOS/garmin/{name}DE.jpg'
        for name in (
            'GarminCheckFitMeasuring', 'GarminCheckFitPassed',
            'GarminCheckLiveCountdown', 'GarminDataUnsent',
            'GarminPairBluetooth', 'GarminPairButton', 'GarminPairMenuSettings',
            'GarminPairMenuConnectivity', 'GarminPairMenuPhone', 'GarminPairMenuPairPhone',
            'GarminPairSearch', 'GarminPairCirqaBluetooth', 'GarminPairCirqaCharge',
            'GarminPairCirqaLight', 'GarminPairCirqaSearch',
        )
    },
}
# Raw HTML images must be copied explicitly; Sphinx does not collect their src.
RAW = {
    '_static/AndroidGarminConfig.png': 'Social/Android/garmin/SocialAndroidGarminConfig1DE.jpg',
    '_static/AndroidGarminStart.png': 'Social/Android/overview/SocialAndroidMenuDE.jpg',
    '_static/AndroidGarminOverview.png': 'Social/Android/garmin/SocialAndroidAdminGarmin.jpg',
    '_static/AndroidGarminConsole.png': 'Social/Android/garmin/SocialAndroidAdminGarminConsole.jpg',

    '_static/GarminPairingProcess.png': 'Social/iOS/garmin/SocialGarminPairDE.PNG',
    '_static/GarminPair2.png': 'Social/iOS/garmin/GarminPairingStart.jpg',
    '_static/GarminPair3.png': 'Social/iOS/garmin/GarminPairingGuide1.jpg',
    '_static/GarminPair4.png': 'Social/iOS/garmin/GarminPairingGuide2.jpg',
    '_static/GarminPair5.png': 'Social/iOS/garmin/GarminPairingGuide3.jpg',
    '_static/GarminPair6.png': 'Social/iOS/garmin/GarminPairingGuide4.jpg',
    '_static/GarminPairingSelect.png': 'Social/iOS/garmin/SocialGarminSearchDE.PNG',
    '_static/GarminDashboardConfigAfterPairing.png': 'Social/iOS/garmin/SocialGarminConfigDE.PNG',
    '_static/GarminStart.png': 'Social/iOS/overview/SocialMenu1.jpg',
    '_static/GarminDashboardConnected.png': 'Social/iOS/garmin/SocialGarminDashboard.PNG',
    '_static/GarminDashboardParticipantEN.jpg': 'Social/iOS/garmin/SocialGarminDashboardVivoactiveDE.jpg',
    '_static/GarminDashboardUnconnected.png': 'Social/iOS/garmin/SocialGarminEmpty.png',
    '_static/GarminDashboardConfig.png': 'Social/iOS/garmin/SocialAdminGarminDebugConfig.jpg',
    '_static/GarminDashboardAdvanced.png': 'Social/iOS/garmin/SocialAdminGarminDebugSDK.jpg',
    '_static/GarminDashboardConsole1.png': 'Social/iOS/garmin/SocialAdminGarminDebugConsole.jpg',
}


def configure(app):
    app.tags.add('language_' + (app.config.language or 'en').split('_')[0])


def localize_directives(app, doctree):
    if app.config.language != 'de':
        return
    for node in doctree.findall(nodes.image):
        filename = DIRECTIVES.get(node['uri'])
        if filename:
            uri = 'image/DE/' + filename
            if not (Path(app.srcdir) / uri).is_file():
                raise FileNotFoundError(f'Missing German screenshot: {uri}')
            node['uri'] = uri
            app.env.note_dependency(uri)


def copy_raw_assets(app, exception):
    if exception is not None or app.builder.format != 'html' or app.config.language != 'de':
        return
    # Include extras referenced by translated raw HTML (e.g. the new pairing guide).
    source = Path(app.srcdir) / 'image/DE'
    destination = Path(app.outdir) / '_static/DE'
    destination.mkdir(parents=True, exist_ok=True)
    for path in source.rglob('*'):
        if path.suffix.lower() in {'.png', '.jpg', '.jpeg'}:
            target = destination / path.relative_to(source)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, target)


def setup(app):
    app.add_config_value('german_screenshot_overrides', {'directives': DIRECTIVES, 'raw': RAW}, 'env')
    app.connect('builder-inited', configure)
    # Run before Sphinx's image collector so the replacement is copied correctly.
    app.connect('doctree-read', localize_directives, priority=100)
    app.connect('build-finished', copy_raw_assets)
    return {'version': '1.0', 'parallel_read_safe': True, 'parallel_write_safe': True}
