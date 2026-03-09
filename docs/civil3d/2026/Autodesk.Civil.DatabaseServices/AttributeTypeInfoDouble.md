This class represents property type information for properties that contain a double value or range.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      [Autodesk.Civil.DatabaseServicesAttributeTypeInfo](AttributeTypeInfo.md)\
        Autodesk.Civil.DatabaseServicesAttributeTypeInfoDouble\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class AttributeTypeInfoDouble : AttributeTypeInfo
```

#### VB

```
Public Class AttributeTypeInfoDouble
	Inherits AttributeTypeInfo
```

#### C++

```
public ref class AttributeTypeInfoDouble : public AttributeTypeInfo
```

The AttributeTypeInfoDouble type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [AttributeTypeInfoDouble(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/418c0ad0-dc32-b05c-51db-10a866d186bd.htm) | Initializes a new instance of the AttributeTypeInfoDouble class |
|  | [AttributeTypeInfoDouble(String, AttributeTypeInfoDoubleDataType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1fbcf13b-1a92-394c-ab31-cb2af9f5226a.htm) | Initializes a new instance of the AttributeTypeInfoDouble class |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [DataType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a3afe307-ea17-4c80-bad0-8d262d5c6cb2.htm) | Gets or sets the data type for the user defined property. |
|  | [DefaultValue](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/72abcac2-75a3-357b-5a76-a1975ee9ff2c.htm) |  |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b511b608-4752-fc2b-7437-04f3d8f77a65.htm) | Gets or sets the AttributeTypeInfo description.  (Inherited from [AttributeTypeInfo](AttributeTypeInfo.md)) |
|  | [LowerBoundInclusive](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d4c6081b-1298-d3e3-6de5-461f2d0922b3.htm) | Gets or sets whether or not the lower bound value is included in the property range. |
|  | [LowerBoundValue](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/63ac3690-c6f5-530b-1f3e-441416eb7714.htm) | Gets or sets the lowest value allowed in the range. |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c6ebae7b-7a32-5f20-c4ce-2af8e7540d0e.htm) | Gets or sets the AttributeTypeInfo name.  (Inherited from [AttributeTypeInfo](AttributeTypeInfo.md)) |
|  | [UpperBoundInclusive](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/43a1c171-db28-84b7-c023-8ee5c9830c37.htm) | Gets or sets whether or not the upper bound value is included in the property range. |
|  | [UpperBoundValue](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3ba1cce2-0ca0-fa19-d587-76c5f34e19b8.htm) | Gets or sets the highest value allowed in the range. |
|  | [UseDefaultValue](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/959ce144-a0b0-7f73-5200-55678a28dcb5.htm) | Gets or sets whether to use the default value for the AttributeTypeInfo.  (Inherited from [AttributeTypeInfo](AttributeTypeInfo.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
