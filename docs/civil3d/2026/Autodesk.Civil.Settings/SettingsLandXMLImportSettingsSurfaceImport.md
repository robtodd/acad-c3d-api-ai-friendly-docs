SurfaceImport settings for LandXML importing.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.SettingsSettingsLandXMLImportSettingsSurfaceImport\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class SettingsSurfaceImport : TreeOidWrapper
```

#### VB

```
Public NotInheritable Class SettingsSurfaceImport
	Inherits TreeOidWrapper
```

#### C++

```
public ref class SettingsSurfaceImport sealed : public TreeOidWrapper
```

The SettingsLandXMLImportSettingsSurfaceImport type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AddOperationForBreakLines](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/32f189b9-70ce-9259-56e0-df03db58defc.htm) | Specifies whether to add surface operation for BreakLines. |
|  | [BreakLineAsFeatureLineSiteCreation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3333a8ad-22ec-8594-05eb-3fe1dd5e49f6.htm) | Gets the site to be used when breakline is to be imported as feature line. |
|  | [BreakLineAsFeatureLineSiteCreationId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/371c5926-182f-7c5d-a73f-5bf3c54847ca.htm) | Gets the site object Id to be used when breakline is to be imported as feature line. |
|  | [ConvertSurveyFootToInternationalFoot](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1e5ed366-8e70-df4b-3479-2d1445c15b3c.htm) | Specifies whether to convert survey foot to international foot. |
|  | [CreateBreakLinesPropertySetData](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/69797a48-1122-e78f-c0f8-ede439b7b3e2.htm) | Specifies whether to create Property Set Data for BreakLines. |
|  | [CreateSnapshotAfterImport](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/88323df7-7175-f1f7-7d7b-08a7eed3fbce.htm) | After importing surface data, a snapshot can automatically be created. By creating a snapshot after importing a LandXML file, Autodesk Civil 3D does not attempt to find and open the LandXML file each time the surface is built. |
|  | [CreateSourceDataInDrawing](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d781c3ec-4070-c6e3-91d4-27c815500363.htm) | Imports the surface source data (breaklines, contours, points, and chains) into the drawing as 3D polylines and points. |
|  | [SurfaceData](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4bda4dd5-b8ad-fbf5-399a-972116272480.htm) | Specifies how to import the data. |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
