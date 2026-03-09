Representing a formattable number's settings, this is the base class for many other formattable number measurement.

**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public abstract class SettingsFormatNumber<TFormat> : SettingsAmbient.SettingsUnitlessNumber
where TFormat : struct, new()
```

#### Visual Basic

```
Public MustInherit Class SettingsFormatNumber(Of TFormat As {Structure, New}) _
	Inherits SettingsAmbient.SettingsUnitlessNumber
```

#### Visual C++

```
generic<typename TFormat>
where TFormat : value class, gcnew()
public ref class SettingsFormatNumber abstract : public SettingsAmbient.SettingsUnitlessNumber
```

## Type Parameters

TFormat

## Inheritance Hierarchy

System.Object\
  System.MarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        [Autodesk.Civil.Settings.SettingsAmbient.SettingsUnitlessNumber](SettingsAmbient.SettingsUnitlessNumber.md)\
          Autodesk.Civil.Settings.SettingsAmbient.SettingsFormatNumber<TFormat>\
            [Autodesk.Civil.Settings.SettingsAmbient.SettingsGrade](SettingsAmbient.SettingsGrade.md)\
            [Autodesk.Civil.Settings.SettingsAmbient.SettingsGradeSlope](SettingsAmbient.SettingsGradeSlope.md)\
            [Autodesk.Civil.Settings.SettingsAmbient.SettingsSlope](SettingsAmbient.SettingsSlope.md)\

## See Also

[SettingsAmbient.SettingsFormatNumber<TFormat> Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/37704231-5b13-95ab-79c0-1a342fd86d45.htm)

[Autodesk.Civil.Settings Namespace](_index.md)
