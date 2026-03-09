The base class for property type information. Derived classes define different types of user-defined properties.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      Autodesk.Civil.DatabaseServicesAttributeTypeInfo\
        [More](#fullInheritance)\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class AttributeTypeInfo : DisposableWrapper
```

#### VB

```
Public Class AttributeTypeInfo
	Inherits DisposableWrapper
```

#### C++

```
public ref class AttributeTypeInfo : public DisposableWrapper
```

The AttributeTypeInfo type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [DefaultValue](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c9c4ae53-63b7-b5ee-6395-0f128ed4a244.htm) | Gets or sets the default value for the AttributeTypeInfo. |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b511b608-4752-fc2b-7437-04f3d8f77a65.htm) | Gets or sets the AttributeTypeInfo description. |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c6ebae7b-7a32-5f20-c4ce-2af8e7540d0e.htm) | Gets or sets the AttributeTypeInfo name. |
|  | [UseDefaultValue](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/959ce144-a0b0-7f73-5200-55678a28dcb5.htm) | Gets or sets whether to use the default value for the AttributeTypeInfo. |

## Remarks

The classes derived from AttributeTypeInfo are used by [!:UDPClassification] to create and define user-defined properties.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      Autodesk.Civil.DatabaseServicesAttributeTypeInfo\
        [Autodesk.Civil.DatabaseServicesAttributeTypeInfoBool](AttributeTypeInfoBool.md)\
        [Autodesk.Civil.DatabaseServicesAttributeTypeInfoDouble](AttributeTypeInfoDouble.md)\
        [Autodesk.Civil.DatabaseServicesAttributeTypeInfoEnum](AttributeTypeInfoEnum.md)\
        [Autodesk.Civil.DatabaseServicesAttributeTypeInfoInt](AttributeTypeInfoInt.md)\
        [Autodesk.Civil.DatabaseServicesAttributeTypeInfoString](AttributeTypeInfoString.md)\
