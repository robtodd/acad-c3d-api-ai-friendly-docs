Controls ambient settings for corridors.

**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public class SettingsCorridor : SettingsAmbient
```

#### Visual Basic

```
Public Class SettingsCorridor _
	Inherits SettingsAmbient
```

#### Visual C++

```
public ref class SettingsCorridor : public SettingsAmbient
```

## Examples

CopyC#

```
1// Get the Corridor ambient settings root object
2CivilDocument doc = CivilApplication.ActiveDocument;
3Editor ed = Application.DocumentManager.MdiActiveDocument.Editor;
4SettingsCorridor oCorridorSettings = doc.Settings.GetSettings<SettingsCorridor>() as SettingsCorridor;
5
6// Set the template so new corridors are named "Corridor"
7// followed by a unique number followed by the name of the
8// corridor's first assembly in parenthesis.
9oCorridorSettings.NameFormat.Corridor.Value = "Corridor <[Next Counter(CP)]>(<[Corridor First Assembly(CP)]>)";
```

## Inheritance Hierarchy

System.Object\
  System.MarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        [Autodesk.Civil.Settings.SettingsAmbient](SettingsAmbient.md)\
          Autodesk.Civil.Settings.SettingsCorridor\
            [Autodesk.Civil.Settings.SettingsCmdCorridorExtractSurfaces](SettingsCmdCorridorExtractSurfaces.md)\
            [Autodesk.Civil.Settings.SettingsCmdCreateAlignFromCorridor](SettingsCmdCreateAlignFromCorridor.md)\
            [Autodesk.Civil.Settings.SettingsCmdCreateCorridor](SettingsCmdCreateCorridor.md)\
            [Autodesk.Civil.Settings.SettingsCmdCreatePointsFromCorridor](SettingsCmdCreatePointsFromCorridor.md)\
            [Autodesk.Civil.Settings.SettingsCmdCreatePolylineFromCorridor](SettingsCmdCreatePolylineFromCorridor.md)\
            [Autodesk.Civil.Settings.SettingsCmdCreateProfileFromCorridor](SettingsCmdCreateProfileFromCorridor.md)\
            [Autodesk.Civil.Settings.SettingsCmdCreateSimpleCorridor](SettingsCmdCreateSimpleCorridor.md)\
            [Autodesk.Civil.Settings.SettingsCmdFeatureLinesFromCorridor](SettingsCmdFeatureLinesFromCorridor.md)\
            [Autodesk.Civil.Settings.SettingsCmdViewEditCorridorSection](SettingsCmdViewEditCorridorSection.md)\

## See Also

[SettingsCorridor Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/6a2390f8-b39a-d7d4-30dd-d94f22708ca4.htm)

[Autodesk.Civil.Settings Namespace](_index.md)
