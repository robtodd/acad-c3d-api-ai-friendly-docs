The profile lable set wrapper class.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                [Autodesk.Civil.DatabaseServices.StylesBaseLabelSetStyle](BaseLabelSetStyle.md)\
                  Autodesk.Civil.DatabaseServices.StylesProfileLabelSetStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class ProfileLabelSetStyle : BaseLabelSetStyle,
	IEnumerable<ProfileLabelSetItem>
```

#### VB

```
Public NotInheritable Class ProfileLabelSetStyle
	Inherits BaseLabelSetStyle
	Implements IEnumerable(Of ProfileLabelSetItem)
```

#### C++

```
public ref class ProfileLabelSetStyle sealed : public BaseLabelSetStyle,
	IEnumerable<ProfileLabelSetItem^>
```

The ProfileLabelSetStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9ec50d70-f7c2-87d3-ae45-97d24cca1184.htm) | Gets the number of label set items.  (Inherited from [BaseLabelSetStyle](BaseLabelSetStyle.md)) |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Item](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/de90c84a-d23a-b484-f53e-1d9f43ecc523.htm) |  |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add(ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b1d84108-6ef4-45fc-c4b2-08d4332f66bb.htm) | Creates a label set item with the given object id, adds it to the collection.  (Inherited from [BaseLabelSetStyle](BaseLabelSetStyle.md)) |
|  | [Add(BaseLabelSetItem, ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ac92cf87-52b7-9f79-af31-958468a1895f.htm) | Creates a minor label set item with the an major station label set item and an minor station label style id, adds it to the collection.  (Inherited from [BaseLabelSetStyle](BaseLabelSetStyle.md)) |
|  | [Add(BaseLabelSetItem, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe5d9b13-89d0-38ec-bb4d-15a40311a3d1.htm) | Creates a minor label set item with the an major station label set item and an minior lable style name, adds it to the collection.  (Inherited from [BaseLabelSetStyle](BaseLabelSetStyle.md)) |
|  | [Add(LabelStyleType, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2f030545-2313-bdfc-9d90-e034a637569a.htm) | Creates a label set item with the given lable style type and name, adds it to the collection.  (Inherited from [BaseLabelSetStyle](BaseLabelSetStyle.md)) |
|  | [AddCrestCurve](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3158383e-573c-5f49-0e1e-46e312d5f8c2.htm) | Creates a label set item of type profile crest curve with the given profile curve object id, adds it to the collection. |
|  | [AddSagCurve](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fbeb4647-7c15-1140-6e13-0c5287115f50.htm) | Creates a label set item of type profile sag curve with the given profile curve object id, adds it to the collection. |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/de6286f9-83b2-57d1-e7ba-1ca9bd35331e.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator for this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/eb585092-bfe9-fc98-129c-039bb74efe2e.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6eba3950-d928-61b0-4470-74589eafe0c4.htm) | Removes an label set item from the collection.  (Inherited from [BaseLabelSetStyle](BaseLabelSetStyle.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
