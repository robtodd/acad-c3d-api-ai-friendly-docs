Representing a unit number's settings, this is the base class for many other unit number based measurement

**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public abstract class SettingsUnitNumber<TUnit> : SettingsAmbient.SettingsUnitlessNumber
where TUnit : struct, new()
```

#### Visual Basic

```
Public MustInherit Class SettingsUnitNumber(Of TUnit As {Structure, New}) _
	Inherits SettingsAmbient.SettingsUnitlessNumber
```

#### Visual C++

```
generic<typename TUnit>
where TUnit : value class, gcnew()
public ref class SettingsUnitNumber abstract : public SettingsAmbient.SettingsUnitlessNumber
```

## Type Parameters

TUnit

## Inheritance Hierarchy

System.Object\
  System.MarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        [Autodesk.Civil.Settings.SettingsAmbient.SettingsUnitlessNumber](SettingsAmbient.SettingsUnitlessNumber.md)\
          Autodesk.Civil.Settings.SettingsAmbient.SettingsUnitNumber<TUnit>\
            [Autodesk.Civil.Settings.SettingsAmbient.SettingsAcceleration](SettingsAmbient.SettingsAcceleration.md)\
            [Autodesk.Civil.Settings.SettingsAmbient.SettingsArea](SettingsAmbient.SettingsArea.md)\
            [Autodesk.Civil.Settings.SettingsAmbient.SettingsCoordinate](SettingsAmbient.SettingsCoordinate.md)\
            [Autodesk.Civil.Settings.SettingsAmbient.SettingsDimension](SettingsAmbient.SettingsDimension.md)\
            [Autodesk.Civil.Settings.SettingsAmbient.SettingsDistance](SettingsAmbient.SettingsDistance.md)\
            [Autodesk.Civil.Settings.SettingsAmbient.SettingsElevation](SettingsAmbient.SettingsElevation.md)\
            [Autodesk.Civil.Settings.SettingsAmbient.SettingsGridCoordinate](SettingsAmbient.SettingsGridCoordinate.md)\
            [Autodesk.Civil.Settings.SettingsAmbient.SettingsPressure](SettingsAmbient.SettingsPressure.md)\
            [Autodesk.Civil.Settings.SettingsAmbient.SettingsSpeed](SettingsAmbient.SettingsSpeed.md)\
            [Autodesk.Civil.Settings.SettingsAmbient.SettingsVolume](SettingsAmbient.SettingsVolume.md)\

## See Also

[SettingsAmbient.SettingsUnitNumber<TUnit> Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/8c8de6df-f6a6-1e4c-b043-44aab16703fe.htm)

[Autodesk.Civil.Settings Namespace](_index.md)
