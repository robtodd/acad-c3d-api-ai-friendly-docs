Part size parameters from a SizeFilterRecord.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServicesPartDataField](../Autodesk.Civil.DatabaseServices/PartDataField.md)\
    Autodesk.Civil.DatabaseServices.StylesSizeFilterField\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class SizeFilterField : PartDataField
```

#### VB

```
Public NotInheritable Class SizeFilterField
	Inherits PartDataField
```

#### C++

```
public ref class SizeFilterField sealed : public PartDataField
```

The SizeFilterField type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Context](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/3603e04e-7662-7909-bcfa-ac135a99ceb0.htm) | Gets the parameter context.  (Inherited from [PartDataField](../Autodesk.Civil.DatabaseServices/PartDataField.md)) |
|  | [ContextString](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7a0284ed-eff8-413e-8985-a799ed391e19.htm) | Gets the parameter context string.  (Inherited from [PartDataField](../Autodesk.Civil.DatabaseServices/PartDataField.md)) |
|  | [DataSource](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/49bbb59b-30b3-5581-e6fa-8244f5e6dd5d.htm) | Gets the parameter data source. |
|  | [DataType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/0a3d13ac-d5da-b7fb-cde2-93a565accea1.htm) | Gets the type of the reserved data.  (Inherited from [PartDataField](../Autodesk.Civil.DatabaseServices/PartDataField.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b270227b-9b62-1288-4c25-90836ab01e6a.htm) | Gets the description of the data field.  (Inherited from [PartDataField](../Autodesk.Civil.DatabaseServices/PartDataField.md)) |
|  | [Index](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/92795616-77ec-5706-69cb-177e9670d650.htm) | Gets the parameter index.  (Inherited from [PartDataField](../Autodesk.Civil.DatabaseServices/PartDataField.md)) |
|  | [IsFromList](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/339d897a-f87e-30b0-bd80-41c8979860ac.htm) | Gets if the value of data field should be set from a fixed list.  (Inherited from [PartDataField](../Autodesk.Civil.DatabaseServices/PartDataField.md)) |
|  | [IsFromRange](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/3c99b5f6-ab08-03dc-a498-bc693893f827.htm) | Gets if the value of data field should be set from a range.  (Inherited from [PartDataField](../Autodesk.Civil.DatabaseServices/PartDataField.md)) |
|  | [IsMultipleSelect](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ac23aed5-3b23-6173-0739-a4dc4285906f.htm) | Gets if multiselecting all the values if the data source of this parameter is "FixedList" |
|  | [IsReadOnly](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b6ff0f7d-817d-b11a-f19a-dbb79d16d30f.htm) | Checks if the data field is read-only.  (Inherited from [PartDataField](../Autodesk.Civil.DatabaseServices/PartDataField.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/78b6a569-92b9-3110-402e-2c712e1064ce.htm) | Gets the name of the data field.  (Inherited from [PartDataField](../Autodesk.Civil.DatabaseServices/PartDataField.md)) |
|  | [Units](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e19f9c4c-2e45-b6af-8c28-8dbe4ca21093.htm) | Gets the parameter units.  (Inherited from [PartDataField](../Autodesk.Civil.DatabaseServices/PartDataField.md)) |
|  | [Value](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d20a2603-52ed-7890-4e28-8f36fac2bd34.htm) | Gets or sets the value. The value type is returned by the DataType property.  (Inherited from [PartDataField](../Autodesk.Civil.DatabaseServices/PartDataField.md)) |
|  | [ValueList](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d97be12d-d907-a513-84d1-38daff649aae.htm) | Gets the list of valid data if the data field is from a fixed list.  (Inherited from [PartDataField](../Autodesk.Civil.DatabaseServices/PartDataField.md)) |
|  | [ValueRange](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/df32df0b-e74c-3526-fc78-ff8d7e58fd8b.htm) | Gets the range of valid data if the data field is from a range.  (Inherited from [PartDataField](../Autodesk.Civil.DatabaseServices/PartDataField.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
