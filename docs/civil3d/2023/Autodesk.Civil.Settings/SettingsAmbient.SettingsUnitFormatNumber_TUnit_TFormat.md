Representing a formattable unit number's settings, this is the base class for many other formattable unit number measurement.

**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public abstract class SettingsUnitFormatNumber<TUnit, TFormat> : SettingsAmbient.SettingsUnitlessNumber
where TUnit : struct, new()
where TFormat : struct, new()
```

#### Visual Basic

```
Public MustInherit Class SettingsUnitFormatNumber(Of TUnit As {Structure, New}, TFormat As {Structure, New}) _
	Inherits SettingsAmbient.SettingsUnitlessNumber
```

#### Visual C++

```
generic<typename TUnit, typename TFormat>
where TUnit : value class, gcnew()
where TFormat : value class, gcnew()
public ref class SettingsUnitFormatNumber abstract : public SettingsAmbient.SettingsUnitlessNumber
```

## Type Parameters

TUnit

TFormat

## Inheritance Hierarchy

System.Object\
  System.MarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        [Autodesk.Civil.Settings.SettingsAmbient.SettingsUnitlessNumber](SettingsAmbient.SettingsUnitlessNumber.md)\
          Autodesk.Civil.Settings.SettingsAmbient.SettingsUnitFormatNumber<TUnit, TFormat>\
            [Autodesk.Civil.Settings.SettingsAmbient.SettingsAngle](SettingsAmbient.SettingsAngle.md)\
            [Autodesk.Civil.Settings.SettingsAmbient.SettingsDirection](SettingsAmbient.SettingsDirection.md)\
            [Autodesk.Civil.Settings.SettingsAmbient.SettingsLatLong](SettingsAmbient.SettingsLatLong.md)\
            [Autodesk.Civil.Settings.SettingsAmbient.SettingsStation](SettingsAmbient.SettingsStation.md)\

## See Also

[SettingsAmbient.SettingsUnitFormatNumber<TUnit, TFormat> Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/3f986714-56ee-5b04-fdfb-f3d053a53b8b.htm)

[Autodesk.Civil.Settings Namespace](_index.md)
