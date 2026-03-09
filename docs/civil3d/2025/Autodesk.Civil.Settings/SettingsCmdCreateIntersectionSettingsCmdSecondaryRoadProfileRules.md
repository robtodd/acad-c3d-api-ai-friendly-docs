Settings for the default secondary road profile rules of new intersection

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.SettingsSettingsCmdCreateIntersectionSettingsCmdSecondaryRoadProfileRules\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class SettingsCmdSecondaryRoadProfileRules : TreeOidWrapper
```

#### VB

```
Public NotInheritable Class SettingsCmdSecondaryRoadProfileRules
	Inherits TreeOidWrapper
```

#### C++

```
public ref class SettingsCmdSecondaryRoadProfileRules sealed : public TreeOidWrapper
```

The SettingsCmdCreateIntersectionSettingsCmdSecondaryRoadProfileRules type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ApplyGradeRules](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/dca52998-cd87-cbc3-3fba-eb0286fd3b6b.htm) | Specifies whether or not to apply grade rules. |
|  | [DistanceRuleToAdjusttheGrade](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/59c4b8ea-a0e1-93d8-9c42-fb48f7d3a264.htm) | Specifies the method that is used to adjust the grade of the secondary road profile. When To Intersection Extents is selected, the grade of the secondary road profile is adjusted to meet the extents of the intersection object. When Specify Distance is used, the grade of the secondary road profile is adjusted by the value that is entered in the Distance Value. |
|  | [DistanceValue](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5fb78c05-512b-7848-6d2f-e71d8699c49f.htm) | Specifes the distance that is used to adjust the grade for the secondary road profile when Specify Distance is selected for Distance Rule to Adjust the Grade. |
|  | [MaximumGrade](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8000a27f-4479-5632-ac51-9b5a12ffef8d.htm) | Specifies the maximum grade that can be used in the profile for the secondary road. |
|  | [MaximumGradeChange](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f34b52de-6970-d41f-d81a-45e29c2e7a2e.htm) | Specifies the maximum grade change that can be used in the profile for the secondary road. |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
